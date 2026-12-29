"""Weather data access, using reproducible local demo data by default."""

import asyncio
import time
from copy import deepcopy
from datetime import datetime, timezone
import os
from typing import Any

import httpx

from app.services.demo_environment import build_environment

OPEN_METEO_FORECAST_URL = "https://api.open-meteo.com/v1/forecast"
REQUEST_TIMEOUT_SECONDS = 10.0
CURRENT_FIELDS = (
    "temperature_2m",
    "relative_humidity_2m",
    "precipitation",
    "rain",
    "wind_speed_10m",
    "time",
)
HOURLY_FIELDS = ("time", "precipitation", "temperature_2m")


class WeatherServiceError(Exception):
    """An expected failure while retrieving or validating weather data."""

    def __init__(self, status_code: int, detail: str) -> None:
        self.status_code = status_code
        self.detail = detail
        super().__init__(detail)


def _require_mapping(payload: Any, name: str) -> dict[str, Any]:
    if not isinstance(payload, dict):
        raise WeatherServiceError(502, f"Open-Meteo response is missing a valid {name} object.")
    return payload


def _is_finite_number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool) and float(value) == float(value) and abs(float(value)) != float("inf")


def _validate_response(payload: Any) -> tuple[
    dict[str, Any], dict[str, Any], dict[str, Any], dict[str, Any], dict[str, Any]
]:
    body = _require_mapping(payload, "response")
    current = _require_mapping(body.get("current"), "current")
    current_units = _require_mapping(body.get("current_units"), "current_units")
    hourly = _require_mapping(body.get("hourly"), "hourly")
    hourly_units = _require_mapping(body.get("hourly_units"), "hourly_units")

    missing_current = [field for field in CURRENT_FIELDS if current.get(field) is None]
    if missing_current:
        raise WeatherServiceError(
            502,
            "Open-Meteo response is missing current fields: " + ", ".join(missing_current),
        )

    numeric_current = (
        "temperature_2m",
        "relative_humidity_2m",
        "precipitation",
        "rain",
        "wind_speed_10m",
    )
    if not all(_is_finite_number(current[field]) for field in numeric_current) or not isinstance(current["time"], str):
        raise WeatherServiceError(502, "Open-Meteo response contains invalid current measurements.")

    missing_hourly = [field for field in HOURLY_FIELDS if field not in hourly]
    if missing_hourly:
        raise WeatherServiceError(
            502,
            "Open-Meteo response is missing hourly fields: " + ", ".join(missing_hourly),
        )

    hourly_lengths = {
        field: len(hourly[field])
        for field in HOURLY_FIELDS
        if isinstance(hourly[field], list)
    }
    if len(hourly_lengths) != len(HOURLY_FIELDS) or any(length < 24 for length in hourly_lengths.values()):
        raise WeatherServiceError(
            502,
            "Open-Meteo response does not contain 24 hours of valid forecast data.",
        )

    if not all(isinstance(timestamp, str) for timestamp in hourly["time"][:24]):
        raise WeatherServiceError(502, "Open-Meteo response contains invalid hourly timestamps.")
    if not all(_is_finite_number(value) for field in ("precipitation", "temperature_2m") for value in hourly[field][:24]):
        raise WeatherServiceError(502, "Open-Meteo response contains invalid hourly measurements.")

    return body, current, current_units, hourly, hourly_units


async def _fetch_weather_uncached(latitude: float, longitude: float) -> dict[str, Any]:
    """Fetch current and next-24-hour weather data from Open-Meteo."""

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": ",".join(CURRENT_FIELDS[:-1]),
        "hourly": "precipitation,temperature_2m",
        "forecast_hours": 24,
        "timezone": "auto",
    }

    try:
        async with httpx.AsyncClient(timeout=REQUEST_TIMEOUT_SECONDS) as client:
            response = await client.get(OPEN_METEO_FORECAST_URL, params=params)
            response.raise_for_status()
            payload = response.json()
    except httpx.TimeoutException as exc:
        raise WeatherServiceError(504, "Open-Meteo request timed out.") from exc
    except httpx.HTTPStatusError as exc:
        if exc.response.status_code == 429:
            raise WeatherServiceError(
                429, "Open-Meteo rate limit reached."
            ) from exc
        raise WeatherServiceError(
            502,
            f"Open-Meteo returned HTTP {exc.response.status_code}.",
        ) from exc
    except httpx.RequestError as exc:
        raise WeatherServiceError(502, "Could not reach Open-Meteo.") from exc
    except ValueError as exc:
        raise WeatherServiceError(502, "Open-Meteo returned invalid JSON.") from exc

    body, current, current_units, hourly, hourly_units = _validate_response(payload)
    retrieved_at = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")

    return {
        "location": {
            "latitude": body.get("latitude", latitude),
            "longitude": body.get("longitude", longitude),
        },
        "measurements": {
            "current": {
                "timestamp": current["time"],
                "temperature": current["temperature_2m"],
                "relative_humidity": current["relative_humidity_2m"],
                "precipitation": current["precipitation"],
                "rain": current["rain"],
                "wind_speed": current["wind_speed_10m"],
            },
            "hourly": {
                "timestamps": hourly["time"][:24],
                "precipitation": hourly["precipitation"][:24],
                "temperature": hourly["temperature_2m"][:24],
            },
        },
        "units": {
            "current": {
                "temperature": current_units.get("temperature_2m"),
                "relative_humidity": current_units.get("relative_humidity_2m"),
                "precipitation": current_units.get("precipitation"),
                "rain": current_units.get("rain"),
                "wind_speed": current_units.get("wind_speed_10m"),
            },
            "hourly": {
                "precipitation": hourly_units.get("precipitation"),
                "temperature": hourly_units.get("temperature_2m"),
            },
        },
        "data_source": {
            "name": "Open-Meteo Forecast API",
            "url": OPEN_METEO_FORECAST_URL,
        },
        "retrieved_at": retrieved_at,
    }


def _demo_weather(latitude: float, longitude: float, scenario: str) -> dict[str, Any]:
    environment = build_environment(latitude=latitude, longitude=longitude, scenario=scenario)
    location = environment["location"]
    current = environment["weather"]
    hourly = environment["hourly_forecast"]
    retrieved_at = environment["generated_at"]
    return {
        "location": {
            "id": location["id"],
            "name": location["name"],
            "state": location["state"],
            "district": location["district"],
            "latitude": location["latitude"],
            "longitude": location["longitude"],
        },
        "measurements": {
            "current": {
                "timestamp": retrieved_at,
                "temperature": current["temperature_c"],
                "relative_humidity": current["humidity_percent"],
                "precipitation": current["precipitation_mm"],
                "rain": current["precipitation_mm"],
                "wind_speed": current["wind_speed_kmh"],
            },
            "hourly": {
                "timestamps": [item["timestamp"] for item in hourly],
                "precipitation": [item["precipitation_mm"] for item in hourly],
                "temperature": [current["temperature_c"]] * len(hourly),
            },
        },
        "units": {
            "current": {
                "temperature": "°C",
                "relative_humidity": "%",
                "precipitation": "mm",
                "rain": "mm",
                "wind_speed": "km/h",
            },
            "hourly": {"precipitation": "mm", "temperature": "°C"},
        },
        "data_source": {
            "name": "WEW Kendra seeded local demo dataset",
            "type": "synthetic",
            "live_api": False,
        },
        "retrieved_at": retrieved_at,
        "demo_data": True,
        "scenario": environment["scenario"],
        "demo_environment": environment,
    }
# Weather cache and rate-limit protection

CACHE_TTL = 900
MAX_CACHE_SIZE = 256
RATE_LIMIT_COOLDOWN = 900

_weather_cache = {}
_weather_lock = asyncio.Lock()
_cooldown_until = 0.0


async def fetch_weather(
    latitude: float, longitude: float, scenario: str = "moderate-rainfall"
) -> dict[str, Any]:

    global _cooldown_until

    demo_mode = os.getenv("DATA_MODE", "demo").strip().casefold() != "live"
    key = (latitude, longitude, scenario if demo_mode else "live")

    async with _weather_lock:
        now = time.monotonic()

        cached = _weather_cache.get(key)

        if cached and now - cached[0] < CACHE_TTL:
            return deepcopy(cached[1])

        if now < _cooldown_until:
            raise WeatherServiceError(
                503,
                "Weather provider temporarily rate limited."
            )

        try:
            if demo_mode:
                try:
                    result = _demo_weather(latitude, longitude, scenario)
                except ValueError as exc:
                    raise WeatherServiceError(422, str(exc)) from exc
            else:
                result = await _fetch_weather_uncached(latitude, longitude)

        except WeatherServiceError as exc:
            if exc.status_code == 429:
                _cooldown_until = (
                    time.monotonic() + RATE_LIMIT_COOLDOWN
                )

                raise WeatherServiceError(
                    503,
                    "Weather provider temporarily rate limited."
                ) from exc

            raise

        if len(_weather_cache) >= MAX_CACHE_SIZE:
            oldest = min(
                _weather_cache,
                key=lambda k: _weather_cache[k][0]
            )
            del _weather_cache[oldest]

        _weather_cache[key] = (
            time.monotonic(),
            deepcopy(result)
        )

        return result
