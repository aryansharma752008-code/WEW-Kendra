"""India location search using the Open-Meteo Geocoding API."""

import math
from typing import Any

import httpx


OPEN_METEO_GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
REQUEST_TIMEOUT_SECONDS = 10.0


class LocationServiceError(Exception):
    """An expected failure while retrieving or validating location data."""

    def __init__(self, status_code: int, detail: str) -> None:
        self.status_code = status_code
        self.detail = detail
        super().__init__(detail)


def _is_finite_number(value: Any) -> bool:
    return (
        isinstance(value, (int, float))
        and not isinstance(value, bool)
        and math.isfinite(float(value))
    )


def _normalize_result(item: Any) -> dict[str, Any] | None:
    if not isinstance(item, dict):
        return None

    country_code = item.get("country_code")
    if country_code != "IN":
        return None

    name = item.get("name")
    latitude = item.get("latitude")
    longitude = item.get("longitude")
    if (
        not isinstance(name, str)
        or not name.strip()
        or not _is_finite_number(latitude)
        or not _is_finite_number(longitude)
    ):
        return None

    admin1 = item.get("admin1")
    admin2 = item.get("admin2")
    return {
        "id": item.get("id"),
        "name": name.strip(),
        "admin1": admin1 if isinstance(admin1, str) and admin1.strip() else None,
        "admin2": admin2 if isinstance(admin2, str) and admin2.strip() else None,
        "state": admin1 if isinstance(admin1, str) and admin1.strip() else None,
        "district": admin2 if isinstance(admin2, str) and admin2.strip() else None,
        "country": item.get("country") if isinstance(item.get("country"), str) else None,
        "country_code": country_code,
        "latitude": float(latitude),
        "longitude": float(longitude),
        "timezone": item.get("timezone") if isinstance(item.get("timezone"), str) else None,
    }


async def search_locations(query: str, language: str, limit: int) -> list[dict[str, Any]]:
    """Search India locations and return only validated Open-Meteo records."""

    params = {
        "name": query,
        "countryCode": "IN",
        "count": limit,
        "language": language,
        "format": "json",
    }

    try:
        async with httpx.AsyncClient(timeout=REQUEST_TIMEOUT_SECONDS) as client:
            response = await client.get(OPEN_METEO_GEOCODING_URL, params=params)
            response.raise_for_status()
            payload = response.json()
    except httpx.TimeoutException as exc:
        raise LocationServiceError(504, "Open-Meteo geocoding request timed out.") from exc
    except httpx.HTTPStatusError as exc:
        raise LocationServiceError(
            502,
            f"Open-Meteo geocoding returned HTTP {exc.response.status_code}.",
        ) from exc
    except httpx.RequestError as exc:
        raise LocationServiceError(502, "Could not reach Open-Meteo geocoding.") from exc
    except ValueError as exc:
        raise LocationServiceError(502, "Open-Meteo geocoding returned invalid JSON.") from exc

    if not isinstance(payload, dict):
        raise LocationServiceError(502, "Open-Meteo geocoding response is malformed.")
    if payload.get("error") is True:
        reason = payload.get("reason")
        detail = reason if isinstance(reason, str) and reason else "Open-Meteo geocoding request failed."
        raise LocationServiceError(502, detail)

    # Open-Meteo omits `results` for a valid search with no matches.
    upstream_results = payload.get("results", [])
    if not isinstance(upstream_results, list):
        raise LocationServiceError(502, "Open-Meteo geocoding results are malformed.")

    return [
        normalized
        for item in upstream_results
        if (normalized := _normalize_result(item)) is not None
    ]
