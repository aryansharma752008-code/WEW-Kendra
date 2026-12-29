import unittest
from datetime import datetime, timedelta, timezone

from app.services.risk_service import assess_rainfall_risk
from app.services.warning_service import build_warnings


def weather(values):
    now = datetime.now(timezone.utc)
    return {
        "location": {"latitude": 27.1767, "longitude": 78.0081},
        "measurements": {
            "current": {"precipitation": values[0]},
            "hourly": {
                "timestamps": [(now + timedelta(hours=hour)).isoformat() for hour in range(24)],
                "precipitation": values,
            },
        },
        "units": {"current": {"precipitation": "mm"}},
        "data_source": {"name": "test forecast"},
        "retrieved_at": now.isoformat(),
    }


class WarningTests(unittest.TestCase):
    def test_elevated_rainfall_produces_expiring_prototype_warnings(self):
        sample = weather([20.0] * 24)
        result = build_warnings(sample, assess_rainfall_risk(sample))
        self.assertEqual(len(result["warnings"]), 3)
        self.assertEqual(result["risk_assessment"]["rainfall_accumulation"]["12h"]["value"], 240.0)
        for warning in result["warnings"]:
            self.assertIn("not_official", warning["warning_type"])
            self.assertGreater(datetime.fromisoformat(warning["expires_at"].replace("Z", "+00:00")), datetime.fromisoformat(warning["generated_at"].replace("Z", "+00:00")))

    def test_normal_and_stale_data_do_not_generate_warnings(self):
        sample = weather([0.0] * 24)
        self.assertEqual(build_warnings(sample, assess_rainfall_risk(sample))["warnings"], [])
        sample["retrieved_at"] = (datetime.now(timezone.utc) - timedelta(hours=8)).isoformat()
        self.assertEqual(build_warnings(sample, assess_rainfall_risk(sample))["warnings"], [])

    def test_missing_hourly_data_does_not_generate_warnings(self):
        sample = weather([20.0] * 24)
        sample["measurements"]["hourly"]["precipitation"][3] = None
        self.assertEqual(build_warnings(sample, assess_rainfall_risk(sample))["warnings"], [])
