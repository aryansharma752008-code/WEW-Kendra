"""Citizen profile and preference assessment; sensitive updates require confirmation."""

from typing import Any

from pydantic import BaseModel, ConfigDict, Field

from app.agents.common import result


class CitizenProfileInput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    profile: dict[str, Any] = Field(default_factory=dict)
    preferences: dict[str, Any] = Field(default_factory=dict)
    saved_locations: list[str] = Field(default_factory=list, max_length=20)
    accessibility_requirements: list[str] = Field(default_factory=list, max_length=20)
    requested_update: dict[str, Any] | None = None
    confirmation: bool = False


def run(payload: dict[str, Any]) -> dict[str, Any]:
    request = CitizenProfileInput.model_validate(payload)
    sensitive = {"phone", "emergency_contact", "accessibility_requirements", "household"}
    update = request.requested_update or {}
    needs_confirmation = any(key in sensitive for key in update)
    approved = bool(update) and (not needs_confirmation or request.confirmation)
    return result("citizen-profile", {
        "profile": request.profile,
        "preferences": request.preferences,
        "saved_locations": request.saved_locations,
        "preparedness_considerations": request.accessibility_requirements,
        "requested_update": update if approved else None,
        "update_applied": False,
        "confirmation_required": bool(update) and needs_confirmation and not request.confirmation,
        "note": "Profile changes are not persisted by this agent; use the authenticated profile API.",
    }, tools=["profile_input_validation", "preparedness_assessment"])
