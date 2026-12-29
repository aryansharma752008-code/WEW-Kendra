"""Advisory report checks; this agent cannot approve or reject reports."""

from datetime import datetime, timezone
from typing import Any

from pydantic import BaseModel, ConfigDict, Field

from app.agents.common import result


class ReportVerificationInput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    report: dict[str, Any]
    existing_reports: list[dict[str, Any]] = Field(default_factory=list, max_length=1000)


def run(payload: dict[str, Any]) -> dict[str, Any]:
    request = ReportVerificationInput.model_validate(payload)
    report = request.report
    issues = []
    for key in ("category", "description", "latitude", "longitude", "created_at"):
        if report.get(key) in (None, ""):
            issues.append(f"Missing required field: {key}")
    try:
        latitude, longitude = float(report.get("latitude")), float(report.get("longitude"))
        if not -90 <= latitude <= 90 or not -180 <= longitude <= 180:
            issues.append("Coordinates are outside valid geographic bounds.")
    except (TypeError, ValueError):
        issues.append("Coordinates are invalid.")
    try:
        timestamp = datetime.fromisoformat(str(report.get("created_at", "")).replace("Z", "+00:00"))
        if timestamp > datetime.now(timezone.utc).replace(tzinfo=timestamp.tzinfo):
            issues.append("Report timestamp is in the future.")
    except ValueError:
        issues.append("Report timestamp is invalid.")
    duplicate = any(
        str(existing.get("category")) == str(report.get("category"))
        and str(existing.get("description", "")).casefold() == str(report.get("description", "")).casefold()
        for existing in request.existing_reports
    )
    return result("report-verification", {
        "advisory_status": "flagged_for_review" if issues or duplicate else "checks_passed",
        "issues": issues,
        "possible_duplicate": duplicate,
        "confidence": 0.65 if not issues and not duplicate else 0.35,
        "official_decision": None,
        "human_review_required": True,
    }, tools=["required_field_validation", "coordinate_validation", "duplicate_comparison"])
