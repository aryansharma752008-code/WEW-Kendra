"""Rainfall-based risk assessment API routes."""

import math

from fastapi import APIRouter, HTTPException, Query

from app.services.risk_service import RiskAnalysisError, assess_rainfall_risk
from app.services.weather_service import WeatherServiceError, fetch_weather


router = APIRouter(prefix="/api/risk", tags=["risk"])


@router.get("/assessment")
async def get_risk_assessment(
    latitude: float = Query(..., ge=-90, le=90, description="Latitude in decimal degrees"),
    longitude: float = Query(..., ge=-180, le=180, description="Longitude in decimal degrees"),
):
    """Assess rainfall-related waterlogging indicators for a coordinate."""

    if not math.isfinite(latitude) or not math.isfinite(longitude):
        raise HTTPException(status_code=422, detail="Latitude and longitude must be finite decimal coordinates.")
    try:
        weather = await fetch_weather(latitude, longitude)
        rainfall_assessment = assess_rainfall_risk(weather)
        environmental = weather.get("demo_environment", {}).get("risk_assessment")
        if not isinstance(environmental, dict):
            return rainfall_assessment
        return {
            **environmental,
            "location": weather.get("location"),
            "scenario": weather.get("scenario"),
            "rainfall_assessment": rainfall_assessment,
            "data_source": weather.get("data_source"),
            "generated_at": weather.get("retrieved_at"),
        }
    except WeatherServiceError as exc:
        raise HTTPException(status_code=exc.status_code, detail=exc.detail) from exc
    except RiskAnalysisError as exc:
        raise HTTPException(status_code=exc.status_code, detail=exc.detail) from exc
