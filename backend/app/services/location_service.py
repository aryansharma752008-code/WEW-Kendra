"""Offline search over the bundled Indian demonstration location catalog."""

from typing import Any

from app.services.demo_environment import search_locations as search_demo_locations


class LocationServiceError(Exception):
    """An invalid query against the local demo location catalog."""

    def __init__(self, status_code: int, detail: str) -> None:
        self.status_code = status_code
        self.detail = detail
        super().__init__(detail)


async def search_locations(query: str, language: str, limit: int) -> list[dict[str, Any]]:
    """Search reproducible local profiles; no third-party geocoder is required."""

    if language not in {"en", "hi"}:
        raise LocationServiceError(422, "Supported location search languages are en and hi.")
    return search_demo_locations(query, limit)
