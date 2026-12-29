"""Emergency coordination checklist with explicit simulation and confirmation boundaries."""

from typing import Any

from pydantic import BaseModel, ConfigDict, Field

from app.agents.common import environment, result


class EmergencyRescueInput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    request: str = Field(min_length=2, max_length=2000)
    location_id: str | None = None
    scenario: str = "moderate-rainfall"
    confirmation: bool = False


def run(payload: dict[str, Any]) -> dict[str, Any]:
    request = EmergencyRescueInput.model_validate(payload)
    env = environment({"location_id": request.location_id, "scenario": request.scenario})
    return result("emergency-rescue", {
        "request_summary": request.request,
        "location": env["location"],
        "selected_agents": ["risk-assessment", "medical-help", "resources", "safe-route-planning"],
        "checklist": [
            "If anyone is in immediate danger, call India's emergency number 112.",
            "Move away from moving water and electrical hazards if you can do so safely.",
            "Share your location and immediate needs with trusted responders or local authorities.",
        ],
        "simulated_request": {"created": False, "confirmation_required": True} if not request.confirmation else
            {"created": False, "confirmation_required": False, "reason": "Persistent rescue request storage is not configured."},
        "dispatch_status": "not_dispatched",
        "notice": "This demo does not contact or dispatch real emergency responders.",
    }, tools=["risk_assessment_context", "resource_guidance", "emergency_checklist"])
