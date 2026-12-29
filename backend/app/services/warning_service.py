"""Provisional rainfall-derived advisories; never official flood warnings."""

from datetime import datetime, timedelta, timezone
from typing import Any


LIMITATION = (
    "Rainfall alone cannot confirm river flooding or street-level waterlogging. "
    "River levels, drainage capacity, elevation and verified flood forecasts are unavailable."
)


def build_warnings(weather: dict[str, Any], risk: dict[str, Any], *, now: datetime | None = None) -> dict[str, Any]:
    generated = now or datetime.now(timezone.utc)
    if generated.tzinfo is None:
        generated = generated.replace(tzinfo=timezone.utc)
    generated = generated.astimezone(timezone.utc)
    timestamp = lambda value: value.isoformat().replace("+00:00", "Z")
    hourly = weather.get("measurements", {}).get("hourly", {})
    times = hourly.get("timestamps", [])
    values = hourly.get("precipitation", [])
    location = weather.get("location")
    category = risk.get("risk_category", "insufficient_data")
    freshness = risk.get("data_freshness", {}).get("status")
    warnings: list[dict[str, Any]] = []
    if category in ("High", "Very High") and freshness == "fresh" and len(times) >= 24 and len(values) >= 24:
        period = {"from": times[0], "through": times[23]}
        accumulation = risk.get("rainfall_accumulation", {})
        conditions = {
            "maximum_hourly_precipitation": risk.get("maximum_hourly_precipitation"),
            "rainfall_accumulation": accumulation,
        }
        common = {
            "severity": category,
            "location": location,
            "expected_conditions": conditions,
            "forecast_period": period,
            "reason": risk.get("contributing_factors", []),
            "precautions": risk.get("recommendations", []),
            "data_source": weather.get("data_source"),
            "generated_at": timestamp(generated),
            "expires_at": timestamp(generated + timedelta(hours=1)),
            "warning_type": "provisional_rainfall_indicator_not_official",
            "limitations": LIMITATION,
        }
        for name in ("heavy_rainfall", "urban_waterlogging_potential", "rainfall_related_flood_potential"):
            warnings.append({"category": name, **common})
    return {
        "location": location,
        "weather": weather,
        "risk_assessment": risk,
        "warnings": warnings,
        "generated_at": timestamp(generated),
        "data_status": freshness or "insufficient_data",
        "limitations": LIMITATION,
        "previous_rainfall": None,
        "previous_rainfall_status": "Not provided by the current Open-Meteo forecast endpoint.",
    }
