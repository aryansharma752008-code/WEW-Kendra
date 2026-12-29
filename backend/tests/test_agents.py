import asyncio
from datetime import datetime, timezone
import unittest
from unittest.mock import patch

from fastapi.testclient import TestClient

from app.agents.registry import AGENTS, run_agent
from app.main import app
from app.orchestration.workflows import run_workflow


class IndependentAgentTests(unittest.TestCase):
    def setUp(self):
        self.gemini_config_patcher = patch(
            "app.services.agent_brain.get_gemini_config",
            return_value=(None, "gemini-test"),
        )
        self.gemini_config_patcher.start()

    def tearDown(self):
        self.gemini_config_patcher.stop()

    def test_all_registered_agents_execute_their_own_input_contracts(self):
        now = datetime.now(timezone.utc).isoformat()
        inputs = {
            "citizen-profile": {"profile": {"name": "Demo"}, "preferences": {}, "saved_locations": ["Delhi"]},
            "user-guide": {"question": "How do I submit a report?"},
            "assistant": {"message": "What is the flood risk?"},
            "weather": {"location_id": "delhi", "scenario": "heavy-rainfall"},
            "flood-prediction": {"location_id": "delhi", "scenario": "heavy-rainfall"},
            "analytics-recovery": {"reports": [{"category": "flooding", "status": "resolved"}]},
            "medical-help": {"question": "What should I do about floodwater?"},
            "report-verification": {"report": {
                "category": "flooding", "description": "Water across the road",
                "latitude": 28.6, "longitude": 77.2, "created_at": now,
            }},
            "safe-route-planning": {"location_id": "delhi", "destination": "shelter", "scenario": "extreme-rainfall"},
            "risk-assessment": {"location_id": "delhi", "scenario": "extreme-rainfall"},
            "notification": {"location_id": "delhi", "scenario": "extreme-rainfall"},
            "resources": {"location_id": "delhi"},
            "vision": {"filename": "demo.jpg", "content_type": "image/jpeg", "size_bytes": 1000},
            "citizen-chatbot": {"message": "How do I stay safe from floodwater?"},
            "emergency-rescue": {"request": "Need emergency preparedness guidance", "location_id": "delhi"},
        }
        self.assertEqual(len(AGENTS), 15)
        for spec in AGENTS:
            with self.subTest(agent=spec.agent_id):
                output = run_agent(spec.agent_id, inputs[spec.agent_id])
                self.assertEqual(output["agent_id"], spec.agent_id)
                self.assertIn(output["status"], {"completed", "unavailable"})
                self.assertTrue(output["tools_used"])

    def test_profile_changes_require_explicit_confirmation(self):
        output = run_agent("citizen-profile", {
            "requested_update": {"phone": "not-persisted"},
            "confirmation": False,
        })
        self.assertTrue(output["result"]["confirmation_required"])
        self.assertFalse(output["result"]["update_applied"])

    def test_report_verification_is_advisory_for_duplicates(self):
        report = {"category": "flooding", "description": "Road flooded", "latitude": 28.6, "longitude": 77.2,
                  "created_at": datetime.now(timezone.utc).isoformat()}
        output = run_agent("report-verification", {"report": report, "existing_reports": [report]})
        self.assertTrue(output["result"]["possible_duplicate"])
        self.assertTrue(output["result"]["human_review_required"])
        self.assertIsNone(output["result"]["official_decision"])

    def test_safe_route_avoids_closed_segments(self):
        output = run_agent("safe-route-planning", {
            "location_id": "delhi", "destination": "shelter", "scenario": "extreme-rainfall",
        })
        self.assertTrue(output["result"]["route_available"])
        self.assertNotIn("junction-west", output["result"]["route_nodes"])
        self.assertIn("LineString", output["result"]["geometry"]["type"])

    def test_route_returns_shortest_and_lower_risk_options(self):
        output = run_agent("safe-route-planning", {
            "location_id": "delhi", "destination": "shelter", "scenario": "normal",
        })
        self.assertEqual(output["result"]["preference"], "lower-risk")
        self.assertTrue(output["result"]["alternative_routes"])
        self.assertEqual(output["result"]["alternative_routes"][0]["preference"], "shortest")

    def test_langgraph_executes_and_aggregates_specialists(self):
        output = asyncio.run(run_workflow(
            message="Assess rainfall and flood risk",
            location_id="delhi",
            scenario="heavy-rainfall",
            requested_agents=["weather", "flood-prediction", "risk-assessment"],
        ))
        self.assertEqual(output["status"], "completed")
        self.assertEqual(set(output["selected_agents"]), {"weather", "flood-prediction", "risk-assessment"})
        self.assertEqual(len(output["agent_results"]), 4)
        self.assertTrue(output["tool_results"])


class AgentApiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.client = TestClient(app)

    def setUp(self):
        self.gemini_config_patcher = patch(
            "app.services.agent_brain.get_gemini_config",
            return_value=(None, "gemini-test"),
        )
        self.gemini_config_patcher.start()

    def tearDown(self):
        self.gemini_config_patcher.stop()

    def test_agent_catalog_and_individual_execution(self):
        catalog = self.client.get("/api/agents")
        self.assertEqual(catalog.status_code, 200)
        self.assertEqual(len(catalog.json()["agents"]), 15)
        weather = next(agent for agent in catalog.json()["agents"] if agent["id"] == "weather")
        self.assertIn("scenario", weather["input_schema"]["properties"])
        response = self.client.post("/api/agents/weather/run", json={"location_id": "delhi", "scenario": "normal"})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["agent_id"], "weather")
        history = self.client.get("/api/agents/weather/history").json()["executions"]
        self.assertTrue(any(item["execution_id"] == response.json()["execution_id"] for item in history))

    def test_agent_catalog_has_independent_contracts_and_direct_runs(self):
        catalog = self.client.get("/api/agents").json()["agents"]
        schemas = {agent["id"]: agent["input_schema"] for agent in catalog}
        self.assertEqual(len(schemas), 15)
        self.assertIn("question", schemas["user-guide"]["properties"])
        self.assertIn("reports", schemas["analytics-recovery"]["properties"])
        self.assertIn("report", schemas["report-verification"]["properties"])
        self.assertIn("message", schemas["citizen-chatbot"]["properties"])
        self.assertIn("request", schemas["emergency-rescue"]["properties"])

        guide = self.client.post(
            "/api/agents/user-guide/run",
            json={"question": "How do I submit a flood report?"},
        )
        chatbot = self.client.post(
            "/api/agents/citizen-chatbot/run",
            json={"message": "How do I avoid floodwater?"},
        )
        self.assertEqual(guide.status_code, 200)
        self.assertEqual(chatbot.status_code, 200)
        self.assertEqual(guide.json()["agent_id"], "user-guide")
        self.assertEqual(chatbot.json()["agent_id"], "citizen-chatbot")
        self.assertNotEqual(guide.json()["result"], chatbot.json()["result"])

    def test_dashboard_health_and_demo_weather_are_local(self):
        page = self.client.get("/")
        self.assertEqual(page.status_code, 200)
        self.assertIn("WEW Kendra", page.text)
        self.assertEqual(self.client.get("/api/health").json()["status"], "healthy")
        results = self.client.get("/api/locations/search", params={"query": "Agra"}).json()["results"]
        self.assertEqual(results[0]["id"], "agra")
        dry = self.client.get("/api/weather", params={
            "latitude": 28.6139, "longitude": 77.209, "scenario": "normal",
        }).json()
        heavy = self.client.get("/api/weather", params={
            "latitude": 28.6139, "longitude": 77.209, "scenario": "heavy-rainfall",
        }).json()
        self.assertTrue(heavy["demo_data"])
        self.assertFalse(heavy["data_source"]["live_api"])
        self.assertGreater(heavy["measurements"]["current"]["precipitation"], dry["measurements"]["current"]["precipitation"])

    def test_google_maps_config_is_optional_and_key_is_delivered_only_to_browser_config(self):
        import os

        with patch.dict(os.environ, {"GOOGLE_MAPS_API_KEY": "restricted-test-key"}):
            configured = self.client.get("/api/maps/config")
        self.assertEqual(configured.status_code, 200)
        self.assertTrue(configured.json()["configured"])
        self.assertEqual(configured.json()["api_key"], "restricted-test-key")

        with patch.dict(os.environ, {"GOOGLE_MAPS_API_KEY": ""}):
            unconfigured = self.client.get("/api/maps/config")
        self.assertEqual(unconfigured.json(), {"configured": False, "api_key": None})

    def test_risk_endpoint_returns_combined_demo_scores(self):
        response = self.client.get("/api/risk/assessment", params={"latitude": 19.076, "longitude": 72.8777})
        self.assertEqual(response.status_code, 200)
        self.assertIn("combined_risk_score", response.json())
        self.assertIn("rainfall_assessment", response.json())

    def test_simulation_is_backend_computed_and_validated(self):
        response = self.client.post("/api/simulation/run", json={
            "location_id": "delhi", "scenario": "extreme-rainfall", "drainage_blockage": 1,
        })
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.json()["simulation"]["hypothetical"])
        self.assertEqual(response.json()["environment"]["drainage_blockage"], 1)
        invalid = self.client.post("/api/simulation/run", json={"location_id": "delhi", "drainage_blockage": 4})
        self.assertEqual(invalid.status_code, 422)


if __name__ == "__main__":
    unittest.main()
