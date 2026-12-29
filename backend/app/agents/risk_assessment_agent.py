"""Location-specific hazard, exposure, and vulnerability assessment."""

from typing import Any

from pydantic import BaseModel, ConfigDict

from app.agents.common import environment, result


class RiskAssessmentInput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    location_id: str | None = None
    city: str | None = None
    scenario: str = "moderate-rainfall"


def run(payload: dict[str, Any]) -> dict[str, Any]:
    request = RiskAssessmentInput.model_validate(payload)
    env = environment(request.model_dump())
    return result("risk-assessment", {
        "location": env["location"],
        "scenario": env["scenario"],
        **env["risk_assessment"],
        "separation": ["environmental hazard", "population exposure", "infrastructure vulnerability"],
    }, tools=["demo_environment_service", "deterministic_risk_engine"])
