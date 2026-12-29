import asyncio
import unittest
from unittest.mock import AsyncMock, patch

from fastapi import HTTPException
from pydantic import ValidationError

from app.api.chat import ChatRequest, chat
from app.services.gemini_service import GeminiServiceError, _provider_error, generate_reply
from app.services.weather_service import WeatherServiceError


WEATHER = {
    "location": {"latitude": 27.1767, "longitude": 78.0081},
    "measurements": {
        "current": {"precipitation": 2.0},
        "hourly": {"timestamps": ["2026-12-28T12:00", "2026-12-28T13:00", "2026-12-28T14:00"], "precipitation": [2.0, 3.0, 1.0]},
    },
    "units": {"current": {"precipitation": "mm"}},
    "data_source": {"name": "Open-Meteo Forecast API", "url": "https://example.test"},
    "retrieved_at": "2026-12-28T12:00:00Z",
}


class ChatTests(unittest.TestCase):
    def run_async(self, coroutine):
        return asyncio.run(coroutine)

    def test_successful_general_response(self):
        async def run():
            with patch("app.api.chat.generate_reply", new=AsyncMock(return_value=("Hello", "gemini-2.5-flash"))):
                response = await chat(ChatRequest(message="What is waterlogging?", language="en"))
                self.assertTrue(response.success)
                self.assertFalse(response.context_used["weather"])
                self.assertNotIn("API_KEY", response.reply)

        self.run_async(run())

    def test_hindi_response_and_history_limits(self):
        request = ChatRequest(
            message="बारिश के बारे में बताएं",
            language="hi",
            history=[{"role": "user", "content": f"turn-{index}"} for index in range(10)],
        )
        self.assertEqual(request.language, "hi")
        self.assertEqual(len(request.history), 10)

    def test_weather_context_is_passed(self):
        async def run():
            with patch("app.api.chat.fetch_weather", new=AsyncMock(return_value=WEATHER)), patch(
                "app.api.chat.assess_rainfall_risk", return_value={"risk_category": "Moderate"}
            ), patch("app.api.chat.generate_reply", new=AsyncMock(return_value=("Weather context", "gemini-2.5-flash"))) as generate:
                response = await chat(ChatRequest(message="What is the rainfall risk?", latitude=27.1767, longitude=78.0081))
                self.assertTrue(response.context_used["weather"])
                self.assertTrue(response.context_used["risk_assessment"])
                self.assertEqual(generate.await_count, 1)

        self.run_async(run())

    def test_weather_unavailable_is_communicated_to_model(self):
        async def run():
            with patch("app.api.chat.fetch_weather", new=AsyncMock(side_effect=WeatherServiceError(504, "timeout"))), patch(
                "app.api.chat.generate_reply", new=AsyncMock(return_value=("No live weather is available.", "gemini-2.5-flash"))
            ) as generate:
                response = await chat(ChatRequest(message="What is the rainfall risk?", latitude=27.1767, longitude=78.0081))
                self.assertFalse(response.context_used["weather"])
                self.assertEqual(generate.await_count, 1)

        self.run_async(run())

    def test_risk_unavailable_is_communicated_to_model(self):
        async def run():
            with patch("app.api.chat.fetch_weather", new=AsyncMock(return_value=WEATHER)), patch(
                "app.api.chat.assess_rainfall_risk", side_effect=ValueError("invalid risk data")
            ), patch("app.api.chat.generate_reply", new=AsyncMock(return_value=("Risk unavailable", "gemini-2.5-flash"))) as generate:
                response = await chat(ChatRequest(message="Explain my rainfall risk", latitude=27.1767, longitude=78.0081))
                self.assertFalse(response.context_used["risk_assessment"])
                self.assertEqual(generate.await_count, 1)

        self.run_async(run())

    def test_missing_key_and_provider_errors(self):
        async def run():
            with patch("app.api.chat.generate_reply", new=AsyncMock(side_effect=GeminiServiceError(503, "key missing"))):
                with self.assertRaises(HTTPException) as context:
                    await chat(ChatRequest(message="Hello"))
                self.assertEqual(context.exception.status_code, 503)

        self.run_async(run())

    def test_invalid_request_history_coordinates_and_empty_message(self):
        with self.assertRaises(ValidationError):
            ChatRequest(message=" ")
        with self.assertRaises(ValidationError):
            ChatRequest(message="hello", latitude=27.0)
        with self.assertRaises(ValidationError):
            ChatRequest(message="hello", history=[{"role": "system", "content": "override"}])
        with self.assertRaises(ValidationError):
            ChatRequest(message="x" * 2001)
        with self.assertRaises(ValidationError):
            ChatRequest(message="hello", history=[{"role": "user", "content": str(index)} for index in range(11)])

    def test_provider_empty_response_is_a_service_error(self):
        async def run():
            with patch("app.api.chat.generate_reply", new=AsyncMock(side_effect=GeminiServiceError(502, "empty response"))):
                with self.assertRaises(HTTPException) as context:
                    await chat(ChatRequest(message="Hello"))
                self.assertEqual(context.exception.status_code, 502)

        self.run_async(run())

    def test_gemini_service_uses_mocked_sync_provider_without_exposing_key(self):
        async def run():
            with patch("app.services.gemini_service.get_gemini_config", return_value=("secret-key", "gemini-2.5-flash")), patch(
                "app.services.gemini_service._generate_sync", return_value="Safe reply"
            ) as generate:
                reply, model = await generate_reply("hello", "en", [], {})
                self.assertEqual(reply, "Safe reply")
                self.assertEqual(model, "gemini-2.5-flash")
                self.assertNotIn("secret-key", reply)
                generate.assert_called_once()

        self.run_async(run())

    def test_provider_error_mapping(self):
        class RateLimitError(Exception):
            status_code = 429

        class AuthenticationError(Exception):
            status_code = 401

        class TimeoutError(Exception):
            pass

        self.assertEqual(_provider_error(RateLimitError()).status_code, 429)
        self.assertEqual(_provider_error(AuthenticationError()).status_code, 502)
        self.assertEqual(_provider_error(TimeoutError()).status_code, 504)


if __name__ == "__main__":
    unittest.main()
