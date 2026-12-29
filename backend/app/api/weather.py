"""Weather API routes."""

import math

from fastapi import APIRouter, HTTPException, Query

from app.services.weather_service import WeatherServiceError, fetch_weather


router = APIRouter(prefix="/api/weather", tags=["weather"])


@router.get("")
async def get_weather(
    latitude: float = Query(..., ge=-90, le=90, description="Latitude in decimal degrees"),
    longitude: float = Query(..., ge=-180, le=180, description="Longitude in decimal degrees"),
    scenario: str = Query("moderate-rainfall", min_length=2, max_length=40),
):
    """Return current weather and the next 24 hours for a coordinate."""

    if not math.isfinite(latitude) or not math.isfinite(longitude):
        raise HTTPException(
            status_code=422,
            detail="Latitude and longitude must be finite decimal coordinates.",
        )

    try:
        return await fetch_weather(latitude, longitude, scenario)
    except WeatherServiceError as exc:
        raise HTTPException(status_code=exc.status_code, detail=exc.detail) from exc


@router.get("/forecast")
async def get_weather_forecast(
    latitude: float = Query(..., ge=-90, le=90),
    longitude: float = Query(..., ge=-180, le=180),
    scenario: str = Query("moderate-rainfall", min_length=2, max_length=40),
):
    return await get_weather(latitude, longitude, scenario)
