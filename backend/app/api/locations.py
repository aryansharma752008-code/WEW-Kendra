"""Location search and India state/UT catalog routes."""

from typing import Literal

from fastapi import APIRouter, HTTPException, Query

from app.services.location_service import (
    OPEN_METEO_GEOCODING_URL,
    LocationServiceError,
    search_locations,
)


router = APIRouter(prefix="/api/locations", tags=["locations"])

INDIAN_STATES = [
    "Andhra Pradesh",
    "Arunachal Pradesh",
    "Assam",
    "Bihar",
    "Chhattisgarh",
    "Goa",
    "Gujarat",
    "Haryana",
    "Himachal Pradesh",
    "Jharkhand",
    "Karnataka",
    "Kerala",
    "Madhya Pradesh",
    "Maharashtra",
    "Manipur",
    "Meghalaya",
    "Mizoram",
    "Nagaland",
    "Odisha",
    "Punjab",
    "Rajasthan",
    "Sikkim",
    "Tamil Nadu",
    "Telangana",
    "Tripura",
    "Uttar Pradesh",
    "Uttarakhand",
    "West Bengal",
]

UNION_TERRITORIES = [
    "Andaman and Nicobar Islands",
    "Chandigarh",
    "Dadra and Nagar Haveli and Daman and Diu",
    "Delhi",
    "Jammu and Kashmir",
    "Ladakh",
    "Lakshadweep",
    "Puducherry",
]


@router.get("/search")
async def search_indian_locations(
    query: str = Query(..., description="City, town, district, or locality name"),
    language: Literal["en", "hi"] = Query("en", description="Result language"),
    limit: int = Query(10, ge=1, le=20, description="Maximum number of results"),
):
    """Search for Indian locations through Open-Meteo geocoding."""

    normalized_query = query.strip()
    if len(normalized_query) < 2:
        raise HTTPException(
            status_code=422,
            detail="Search query must contain at least 2 non-whitespace characters.",
        )

    try:
        results = await search_locations(normalized_query, language, limit)
    except LocationServiceError as exc:
        raise HTTPException(status_code=exc.status_code, detail=exc.detail) from exc

    return {
        "query": normalized_query,
        "language": language,
        "results": results,
        "data_source": {
            "name": "Open-Meteo Geocoding API",
            "url": OPEN_METEO_GEOCODING_URL,
        },
    }


@router.get("/states")
async def list_indian_states_and_union_territories():
    """Return the official India state and Union Territory names used by the API."""

    return {
        "states": [{"name": name, "type": "state"} for name in INDIAN_STATES],
        "union_territories": [
            {"name": name, "type": "union_territory"}
            for name in UNION_TERRITORIES
        ],
        "counts": {
            "states": len(INDIAN_STATES),
            "union_territories": len(UNION_TERRITORIES),
        },
    }
