"""Explainable rainfall-based waterlogging risk baseline.

This module intentionally does not predict flooding. It scores rainfall indicators
only and excludes drainage, terrain, river levels, soil, and official warning
thresholds. The thresholds are provisional prototype values and must be calibrated
against verified historical data before operational use.
"""

from datetime import datetime, timezone
import math
from typing import Any


STALE_AFTER_SECONDS = 6 * 60 * 60
MIN_FORECAST_HOURS = 3

# Provisional prototype thresholds. These are not CWC/IMD warning thresholds.
RISK_THRESHOLDS = {
    "rain_rate_mm": (5.0, 15.0, 30.0),
    "accumulation_3h_mm": (10.0, 25.0, 50.0),
    "accumulation_6h_mm": (20.0, 40.0, 80.0),
    "accumulation_24h_mm": (50.0, 100.0, 150.0),
    "consecutive_rain_hours": (2, 4, 8),
}


class RiskAnalysisError(Exception):
    """Invalid upstream weather data for risk analysis."""

    def __init__(self, status_code: int, detail: str) -> None:
        self.status_code = status_code
        self.detail = detail
        super().__init__(detail)


def _is_number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(float(value))


def _parse_timestamp(value: Any) -> datetime | None:
    if not isinstance(value, str) or not value.strip():
        return None
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None
    return parsed.replace(tzinfo=timezone.utc) if parsed.tzinfo is None else parsed.astimezone(timezone.utc)


def _score_from_thresholds(value: float, thresholds: tuple[float, float, float]) -> int:
    if value >= thresholds[2]:
        return 100
    if value >= thresholds[1]:
        return 50
    if value >= thresholds[0]:
        return 25
    if value > 0:
        return 10
    return 0


def _classify(score: int) -> str:
    if score >= 75:
        return "Very High"
    if score >= 50:
        return "High"
    if score >= 25:
        return "Moderate"
    return "Low"


def _recommendations(category: str) -> list[str]:
    if category == "Very High":
        return [
            "Avoid floodwater and low-lying routes; follow official local advisories.",
            "Keep phones charged and essential documents, water, medicines, and a torch ready.",
            "Contact local emergency services if there is immediate danger.",
        ]
    if category == "High":
        return [
            "Avoid unnecessary travel through waterlogged or low-lying areas.",
            "Monitor official local advisories and keep essential items ready.",
        ]
    if category == "Moderate":
        return [
            "Allow extra travel time and avoid standing water where depth is unknown.",
            "Monitor updated weather information and local advisories.",
        ]
    return [
        "Continue monitoring official local advisories and updated weather information.",
        "Do not interpret low rainfall risk as confirmation that an area is safe.",
    ]


def _insufficient(payload: dict[str, Any], reasons: list[str], status: str = "insufficient_data") -> dict[str, Any]:
    return {
        "location": payload.get("location"),
        "risk_category": "insufficient_data",
        "risk_score": None,
        "assessment_type": "rainfall_related_waterlogging_baseline",
        "status": status,
        "current_precipitation": None,
        "rainfall_accumulation": {},
        "maximum_hourly_precipitation": None,
        "consecutive_rainy_hours": None,
        "rainfall_trend": "unavailable",
        "contributing_factors": reasons,
        "explanation": "A rainfall-based risk category was not produced because the weather data is incomplete or stale.",
        "recommendations": [
            "Check official local weather and disaster-management advisories.",
            "Do not treat this result as confirmation that conditions are safe or unsafe.",
        ],
        "forecast_timestamps": [],
        "data_source": payload.get("data_source"),
        "retrieved_at": payload.get("retrieved_at"),
        "data_freshness": {"status": status, "age_seconds": None},
        "limitations": [
            "This is not a flood prediction or official warning.",
            "Drainage capacity, terrain, river levels, soil conditions, and local vulnerability are not included.",
        ],
    }


def _freshness(payload: dict[str, Any], now: datetime) -> tuple[str, float | None]:
    retrieved = _parse_timestamp(payload.get("retrieved_at"))
    if retrieved is None:
        return "unknown", None
    age = max(0.0, (now.astimezone(timezone.utc) - retrieved).total_seconds())
    return ("stale" if age > STALE_AFTER_SECONDS else "fresh"), age


def assess_rainfall_risk(payload: dict[str, Any], now: datetime | None = None) -> dict[str, Any]:
    """Analyze a response from ``weather_service.fetch_weather``."""

    if not isinstance(payload, dict):
        raise RiskAnalysisError(502, "Weather response is not a valid object.")
    measurements = payload.get("measurements")
    current = measurements.get("current") if isinstance(measurements, dict) else None
    hourly = measurements.get("hourly") if isinstance(measurements, dict) else None
    if not isinstance(current, dict) or not isinstance(hourly, dict):
        raise RiskAnalysisError(502, "Weather response is missing measurements.")

    freshness, age_seconds = _freshness(payload, now or datetime.now(timezone.utc))
    timestamps = hourly.get("timestamps")
    precipitation = hourly.get("precipitation")
    current_precipitation = current.get("precipitation")
    if not _is_number(current_precipitation):
        return _insufficient(payload, ["Current precipitation is missing or invalid."], freshness)
    if not isinstance(timestamps, list) or not isinstance(precipitation, list):
        return _insufficient(payload, ["Hourly timestamps or precipitation is missing."], freshness)
    if len(timestamps) != len(precipitation) or len(timestamps) < MIN_FORECAST_HOURS:
        return _insufficient(payload, ["The forecast does not contain enough aligned hourly data."], freshness)
    if not all(_parse_timestamp(value) is not None for value in timestamps):
        return _insufficient(payload, ["One or more forecast timestamps are invalid."], freshness)
    if not all(_is_number(value) and float(value) >= 0 for value in precipitation):
        return _insufficient(payload, ["One or more hourly precipitation values are invalid."], freshness)
    if freshness != "fresh":
        return _insufficient(payload, ["Weather data is stale or its retrieval time is unavailable."], freshness)

    values = [float(value) for value in precipitation]
    windows: dict[str, float] = {}
    for label, hours in (("1h", 1), ("3h", 3), ("6h", 6), ("12h", 12), ("24h", 24)):
        if len(values) >= hours:
            windows[label] = round(sum(values[:hours]), 3)

    maximum = round(max(values), 3)
    consecutive = 0
    longest = 0
    for value in values:
        consecutive = consecutive + 1 if value > 0 else 0
        longest = max(longest, consecutive)

    midpoint = len(values) // 2
    first_half = sum(values[:midpoint]) / midpoint if midpoint else 0.0
    second_half = sum(values[midpoint:]) / (len(values) - midpoint) if len(values) > midpoint else 0.0
    if second_half > first_half * 1.1 and second_half - first_half > 0.1:
        trend = "increasing"
    elif first_half > second_half * 1.1 and first_half - second_half > 0.1:
        trend = "decreasing"
    else:
        trend = "stable"

    factor_scores = {
        "current_precipitation": _score_from_thresholds(float(current_precipitation), RISK_THRESHOLDS["rain_rate_mm"]),
        "maximum_hourly_precipitation": _score_from_thresholds(maximum, RISK_THRESHOLDS["rain_rate_mm"]),
        "1h_accumulation": _score_from_thresholds(windows.get("1h", 0.0), RISK_THRESHOLDS["rain_rate_mm"]),
        "3h_accumulation": _score_from_thresholds(windows.get("3h", 0.0), RISK_THRESHOLDS["accumulation_3h_mm"]),
        "6h_accumulation": _score_from_thresholds(windows.get("6h", 0.0), RISK_THRESHOLDS["accumulation_6h_mm"]),
        "24h_accumulation": _score_from_thresholds(windows.get("24h", 0.0), RISK_THRESHOLDS["accumulation_24h_mm"]),
        "consecutive_rain": _score_from_thresholds(float(longest), RISK_THRESHOLDS["consecutive_rain_hours"]),
    }
    score = min(100, max(factor_scores.values()) + (5 if trend == "increasing" else 0))
    category = _classify(score)
    factors = [
        f"Maximum hourly precipitation is {maximum} mm.",
        f"The longest consecutive rainy period is {longest} hour(s).",
        f"The rainfall trend across the forecast is {trend}.",
    ]
    for name, factor_score in factor_scores.items():
        if factor_score >= 50:
            factors.append(f"{name.replace('_', ' ').capitalize()} crossed a provisional prototype threshold.")

    units = payload.get("units") if isinstance(payload.get("units"), dict) else {}
    current_units = units.get("current", {}) if isinstance(units.get("current", {}), dict) else {}
    return {
        "location": payload.get("location"),
        "risk_category": category,
        "risk_score": score,
        "assessment_type": "rainfall_related_waterlogging_baseline",
        "status": "fresh",
        "current_precipitation": {"value": float(current_precipitation), "unit": current_units.get("precipitation")},
        "rainfall_accumulation": {label: {"value": value, "unit": current_units.get("precipitation")} for label, value in windows.items()},
        "maximum_hourly_precipitation": {"value": maximum, "unit": current_units.get("precipitation")},
        "consecutive_rainy_hours": longest,
        "rainfall_trend": trend,
        "contributing_factors": factors,
        "explanation": f"This provisional rainfall-only baseline classified the available forecast as {category} with score {score}/100.",
        "recommendations": _recommendations(category),
        "forecast_timestamps": timestamps,
        "data_source": payload.get("data_source"),
        "retrieved_at": payload.get("retrieved_at"),
        "data_freshness": {"status": freshness, "age_seconds": round(age_seconds or 0, 3)},
        "limitations": [
            "This is not a confirmed flood prediction, CWC warning, or IMD warning threshold.",
            "Drainage capacity, terrain, river levels, soil conditions, and local vulnerability are not included.",
            "Thresholds are provisional and require calibration against verified historical data.",
        ],
    }
