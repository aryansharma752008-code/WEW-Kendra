"""Weather agent backed only by deterministic local demo profiles."""

from typing import Any

from pydantic import BaseModel, ConfigDict, Field

from app.agents.common import environment, result


class WeatherInput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    location_id: str | None = None
    city: str | None = None
    latitude: float | None = Field(default=None, ge=-90, le=90)
    longitude: float | None = Field(default=None, ge=-180, le=180)
    scenario: str = "moderate-rainfall"


def run(payload: dict[str, Any]) -> dict[str, Any]:
    request = WeatherInput.model_validate(payload)
    env = environment(request.model_dump())
    return result("weather", {
        "location": env["location"],
        "scenario": env["scenario"],
        "current": env["weather"],
        "hourly_forecast": env["hourly_forecast"],
        "daily_forecast": env["daily_forecast"],
        "summary": f"Synthetic {env['scenario']['name'].lower()} profile for {env['location']['name']}; not a live forecast.",
    }, tools=["demo_weather_service", "rainfall_analytics"])
