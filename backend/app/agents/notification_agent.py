"""Scenario-based notification draft generator; no external delivery is claimed."""

from typing import Any

from pydantic import BaseModel, ConfigDict, Field

from app.agents.common import environment, result


class NotificationInput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    location_id: str | None = None
    city: str | None = None
    scenario: str = "moderate-rainfall"
    previous_risk_score: int | None = Field(default=None, ge=0, le=100)
    notifications_enabled: bool = True


def run(payload: dict[str, Any]) -> dict[str, Any]:
    request = NotificationInput.model_validate(payload)
    env = environment(request.model_dump())
    assessment = env["risk_assessment"]
    score = assessment["combined_risk_score"]
    changed = request.previous_risk_score is None or abs(score - request.previous_risk_score) >= 10
    severity = "critical" if score >= 75 else "high" if score >= 50 else "moderate" if score >= 25 else "info"
    return result("notification", {
        "draft": {
            "title": f"Demo {severity} risk · {env['location']['name']}",
            "message": f"Synthetic {env['scenario']['name'].lower()} scenario; combined demonstration score {score}/100.",
            "severity": severity,
            "category": "flood-risk",
        } if request.notifications_enabled and changed else None,
        "threshold_changed": changed,
        "delivery": "not_sent",
        "note": "This is a draft only; no SMS, push, or official alert was sent.",
    }, tools=["risk_threshold_comparison", "notification_preference_check"])
