"""Location-specific provisional rainfall warning feed."""

import math

from fastapi import APIRouter, HTTPException, Query

from app.services.risk_service import RiskAnalysisError, assess_rainfall_risk
from app.services.warning_service import build_warnings
from app.services.weather_service import WeatherServiceError, fetch_weather


router = APIRouter(prefix="/api/warnings", tags=["warnings"])


@router.get("/assessment")
async def warning_assessment(
    latitude: float = Query(..., ge=-90, le=90),
    longitude: float = Query(..., ge=-180, le=180),
    scenario: str = Query("moderate-rainfall", min_length=2, max_length=40),
):
    if not math.isfinite(latitude) or not math.isfinite(longitude):
        raise HTTPException(status_code=422, detail="Coordinates must be finite.")
    try:
        weather = await fetch_weather(latitude, longitude, scenario)
        return build_warnings(weather, assess_rainfall_risk(weather))
    except (WeatherServiceError, RiskAnalysisError) as exc:
        raise HTTPException(status_code=exc.status_code, detail=exc.detail) from exc
