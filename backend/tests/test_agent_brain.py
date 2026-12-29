import asyncio
import base64
import json
import unittest
from unittest.mock import AsyncMock, patch

from fastapi.testclient import TestClient

from app.agents.registry import AGENTS, run_agent
from app.main import app
from app.services.agent_brain import _AGENT_INSTRUCTIONS, _RESPONSE_SCHEMA, run_agent_with_brain
from app.services.gemini_service import GeminiServiceError, _generate_structured_sync
from app.orchestration.workflows import run_workflow


_BRAIN_JSON = json.dumps({
    "summary": "The deterministic demo result indicates elevated illustrative rainfall.",
    "recommendations": ["Check current guidance from local authorities."],
    "limitations": ["The input is synthetic and is not an official alert."],
    "selected_agents": [],
})


class AgentBrainTests(unittest.TestCase):
    def test_every_registered_agent_has_a_distinct_specialty_instruction(self):
        agent_ids = [spec.agent_id for spec in AGENTS]
        self.assertEqual(set(agent_ids), set(_AGENT_INSTRUCTIONS))
        self.assertEqual(len(set(_AGENT_INSTRUCTIONS.values())), len(agent_ids))

    def test_missing_key_marks_text_agent_as_local_without_claiming_gemini(self):
        async def run():
            with patch("app.services.agent_brain.get_gemini_config", return_value=(None, "gemini-model")):
                output = await run_agent_with_brain("weather", {"location_id": "delhi", "scenario": "normal"})
            self.assertEqual(output["status"], "completed")
            self.assertEqual(output["ai_brain"]["provider"], "local_specialist")
            self.assertFalse(output["ai_brain"]["active"])
            self.assertIn("synthetic", output["result"]["summary"].lower())

        asyncio.run(run())

    def test_configured_brain_adds_interpretation_without_changing_tool_result(self):
        async def run():
            with patch("app.services.agent_brain.get_gemini_config", return_value=("secret", "gemini-test")), patch(
                "app.services.agent_brain.generate_structured_reply",
                new=AsyncMock(return_value=(_BRAIN_JSON, "gemini-test")),
            ) as generate:
                output = await run_agent_with_brain(
                    "flood-prediction",
                    {"location_id": "delhi", "scenario": "heavy-rainfall"},
                )
            self.assertEqual(output["ai_brain"]["provider"], "gemini")
            self.assertTrue(output["ai_brain"]["active"])
            self.assertEqual(output["ai_brain"]["summary"], "The deterministic demo result indicates elevated illustrative rainfall.")
            self.assertEqual(output["result"]["model"], "transparent deterministic demonstration risk engine")
            self.assertIn("not a calibrated flood forecast", generate.await_args.args[0])
            self.assertNotIn("secret", generate.await_args.args[1])

        asyncio.run(run())

    def test_configured_provider_failure_is_not_converted_to_local_success(self):
        async def run():
            with patch("app.services.agent_brain.get_gemini_config", return_value=("secret", "gemini-test")), patch(
                "app.services.agent_brain.generate_structured_reply",
                new=AsyncMock(side_effect=GeminiServiceError(429, "rate limit")),
            ):
                with self.assertRaises(GeminiServiceError):
                    await run_agent_with_brain("user-guide", {"question": "How do I report flooding?"})

        asyncio.run(run())

    def test_gemini_assistant_selects_workflow_specialists_from_allow_list(self):
        assistant_json = json.dumps({
            "summary": "The request is about nearby demo support resources.",
            "recommendations": [],
            "limitations": ["Resources are synthetic demonstration records."],
            "selected_agents": ["resources"],
        })

        async def run():
            with patch("app.services.agent_brain.get_gemini_config", return_value=("secret", "gemini-test")), patch(
                "app.services.agent_brain.generate_structured_reply",
                new=AsyncMock(side_effect=[
                    (assistant_json, "gemini-test"),
                    (_BRAIN_JSON, "gemini-test"),
                ]),
            ) as generate:
                output = await run_workflow(message="Find local shelters", location_id="delhi")
            self.assertEqual(output["selected_agents"], ["resources"])
            self.assertEqual(
                [item["agent_id"] for item in output["agent_results"] if item.get("agent_id") != "assistant"],
                ["resources"],
            )
            self.assertEqual(generate.await_count, 2)

        asyncio.run(run())

    def test_vision_requires_matching_image_bytes_and_configured_gemini(self):
        raw_image = b"\x89PNG\r\n\x1a\nvalid-test-payload"
        image_payload = {
            "filename": "evidence.png",
            "content_type": "image/png",
            "size_bytes": len(raw_image),
            "image_base64": base64.b64encode(raw_image).decode("ascii"),
        }

        invalid = {**image_payload, "size_bytes": len(raw_image) + 1}
        with self.assertRaises(ValueError):
            run_agent("vision", invalid)

        async def run():
            with patch("app.services.agent_brain.get_gemini_config", return_value=(None, "gemini-test")):
                output = await run_agent_with_brain("vision", image_payload)
            self.assertEqual(output["status"], "unavailable")
            self.assertIn("GEMINI_API_KEY", output["error"])

        asyncio.run(run())

    def test_configured_vision_sends_image_to_multimodal_provider(self):
        raw_image = b"\x89PNG\r\n\x1a\nvalid-test-payload"
        payload = {
            "filename": "evidence.png",
            "content_type": "image/png",
            "size_bytes": len(raw_image),
            "image_base64": base64.b64encode(raw_image).decode("ascii"),
        }

        async def run():
            with patch("app.services.agent_brain.get_gemini_config", return_value=("secret", "gemini-test")), patch(
                "app.services.agent_brain.generate_structured_reply",
                new=AsyncMock(return_value=(_BRAIN_JSON, "gemini-test")),
            ) as generate:
                output = await run_agent_with_brain("vision", payload)
            self.assertEqual(output["ai_brain"]["provider"], "gemini")
            self.assertEqual(generate.await_args.kwargs["image"], (raw_image, "image/png"))

        asyncio.run(run())

    def test_individual_agent_api_returns_provider_metadata(self):
        client = TestClient(app)
        with patch("app.services.agent_brain.get_gemini_config", return_value=("secret", "gemini-test")), patch(
            "app.services.agent_brain.generate_structured_reply",
            new=AsyncMock(return_value=(_BRAIN_JSON, "gemini-test")),
        ):
            response = client.post(
                "/api/agents/user-guide/run",
                json={"question": "How do I submit a flood report?"},
            )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["ai_brain"]["provider"], "gemini")
        self.assertNotIn("secret", response.text)

    def test_individual_agent_api_surfaces_configured_provider_failure(self):
        client = TestClient(app)
        with patch("app.services.agent_brain.get_gemini_config", return_value=("secret", "gemini-test")), patch(
            "app.services.agent_brain.generate_structured_reply",
            new=AsyncMock(side_effect=GeminiServiceError(429, "Gemini rate limit reached. Please try again later.")),
        ):
            response = client.post(
                "/api/agents/user-guide/run",
                json={"question": "How do I submit a flood report?"},
            )
        self.assertEqual(response.status_code, 429)
        self.assertNotIn("secret", response.text)

    def test_gemini_schema_is_accepted_by_installed_sdk(self):
        from google.genai import types

        config = types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=_RESPONSE_SCHEMA,
            system_instruction="test",
        )
        self.assertEqual(config.response_mime_type, "application/json")

    def test_structured_provider_call_uses_valid_schema_without_network(self):
        with patch("google.genai.Client") as client_factory:
            client_factory.return_value.models.generate_content.return_value.text = _BRAIN_JSON
            response = _generate_structured_sync(
                "fake-test-key",
                "gemini-test",
                "Test specialist rules.",
                "Test tool context.",
                _RESPONSE_SCHEMA,
            )
        self.assertEqual(response, _BRAIN_JSON)
        call = client_factory.return_value.models.generate_content.call_args.kwargs
        self.assertEqual(call["model"], "gemini-test")
        self.assertEqual(call["config"].response_schema, _RESPONSE_SCHEMA)
        self.assertEqual(call["contents"], "Test tool context.")


if __name__ == "__main__":
    unittest.main()
