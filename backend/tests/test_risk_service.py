import asyncio
import unittest
from datetime import datetime, timedelta, timezone
from unittest.mock import patch

from app.api.risk import get_risk_assessment
from app.services.risk_service import assess_rainfall_risk
from app.services.weather_service import WeatherServiceError
from fastapi import HTTPException


def payload(values, timestamps=None, retrieved_at=None):
    timestamps = timestamps or [f"2026-12-28T{i:02d}:00" for i in range(len(values))]
    return {
        "location": {"latitude": 27.1767, "longitude": 78.0081},
        "measurements": {
            "current": {"precipitation": values[0] if values else 0},
            "hourly": {"timestamps": timestamps, "precipitation": values},
        },
        "units": {"current": {"precipitation": "mm"}},
        "data_source": {"name": "test", "url": "https://example.test"},
        "retrieved_at": retrieved_at or datetime.now(timezone.utc).isoformat(),
    }


class RiskServiceTests(unittest.TestCase):
    def test_zero_rainfall_is_low(self):
        result = assess_rainfall_risk(payload([0.0] * 24))
        self.assertEqual(result["risk_category"], "Low")
        self.assertEqual(result["rainfall_accumulation"]["24h"]["value"], 0.0)

    def test_low_rainfall_is_moderate(self):
        result = assess_rainfall_risk(payload([5.0, 0.0, 0.0]))
        self.assertEqual(result["risk_category"], "Moderate")

    def test_moderate_rainfall_is_high(self):
        result = assess_rainfall_risk(payload([15.0] + [0.0] * 23))
        self.assertEqual(result["risk_category"], "High")

    def test_heavy_rainfall_is_very_high(self):
        result = assess_rainfall_risk(payload([35.0] * 24))
        self.assertEqual(result["risk_category"], "Very High")
        self.assertEqual(result["consecutive_rainy_hours"], 24)

    def test_accumulation_and_trend_are_calculated(self):
        result = assess_rainfall_risk(payload([1.0] * 12 + [4.0] * 12))
        self.assertEqual(result["rainfall_accumulation"]["3h"]["value"], 3.0)
        self.assertEqual(result["rainfall_accumulation"]["6h"]["value"], 6.0)
        self.assertEqual(result["rainfall_accumulation"]["24h"]["value"], 60.0)
        self.assertEqual(result["rainfall_trend"], "increasing")

    def test_missing_values_return_insufficient_data(self):
        result = assess_rainfall_risk(payload([1.0, None, 1.0]))
        self.assertEqual(result["risk_category"], "insufficient_data")

    def test_malformed_precipitation_returns_insufficient_data(self):
        result = assess_rainfall_risk(payload([1.0, "bad", 1.0]))
        self.assertEqual(result["risk_category"], "insufficient_data")

    def test_missing_timestamps_returns_insufficient_data(self):
        result = assess_rainfall_risk(payload([1.0, 1.0, 1.0], timestamps=["bad", "bad", "bad"]))
        self.assertEqual(result["risk_category"], "insufficient_data")

    def test_insufficient_forecast_coverage_returns_insufficient_data(self):
        result = assess_rainfall_risk(payload([1.0, 1.0]))
        self.assertEqual(result["risk_category"], "insufficient_data")

    def test_stale_weather_returns_insufficient_data(self):
        old = (datetime.now(timezone.utc) - timedelta(hours=7)).isoformat()
        result = assess_rainfall_risk(payload([10.0] * 24, retrieved_at=old))
        self.assertEqual(result["risk_category"], "insufficient_data")
        self.assertEqual(result["status"], "stale")

    def test_weather_failure_is_propagated(self):
        async def run():
            with patch("app.api.risk.fetch_weather", side_effect=WeatherServiceError(504, "timeout")):
                with self.assertRaises(HTTPException) as context:
                    await get_risk_assessment(27.1767, 78.0081)
                self.assertEqual(context.exception.status_code, 504)

        asyncio.run(run())


if __name__ == "__main__":
    unittest.main()
