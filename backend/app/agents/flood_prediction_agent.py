"""Explainable deterministic flood and waterlogging risk agent."""

from typing import Any

from pydantic import BaseModel, ConfigDict

from app.agents.common import environment, result


class FloodPredictionInput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    location_id: str | None = None
    city: str | None = None
    scenario: str = "moderate-rainfall"


def run(payload: dict[str, Any]) -> dict[str, Any]:
    request = FloodPredictionInput.model_validate(payload)
    env = environment(request.model_dump())
    return result("flood-prediction", {
        "location": env["location"],
        "scenario": env["scenario"],
        **env["risk_assessment"],
        "model": "transparent deterministic demonstration risk engine",
    }, tools=["demo_environment_service", "deterministic_risk_engine"])
