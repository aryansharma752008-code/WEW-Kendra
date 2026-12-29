"""Incident aggregation and recovery checklist agent."""

from typing import Any

from pydantic import BaseModel, ConfigDict, Field

from app.agents.common import result


class AnalyticsRecoveryInput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    reports: list[dict[str, Any]] = Field(default_factory=list, max_length=5000)
    location: str | None = None


def run(payload: dict[str, Any]) -> dict[str, Any]:
    request = AnalyticsRecoveryInput.model_validate(payload)
    counts: dict[str, int] = {}
    statuses: dict[str, int] = {}
    for report in request.reports:
        category = str(report.get("category", "unknown"))
        status = str(report.get("status", "unknown"))
        counts[category] = counts.get(category, 0) + 1
        statuses[status] = statuses.get(status, 0) + 1
    resolved = sum(value for key, value in statuses.items() if key.casefold() in {"resolved", "closed"})
    total = sum(statuses.values())
    return result("analytics-recovery", {
        "location": request.location,
        "report_count": total,
        "categories": counts,
        "statuses": statuses,
        "resolution_percent": round(resolved * 100 / total) if total else 0,
        "recovery_checklist": [
            "Check local authority advisories before returning to affected areas.",
            "Avoid contaminated standing water and damaged electrical equipment.",
            "Photograph property damage only when safe and report hazards through authorized channels.",
        ],
        "note": "Statistics cover only report records supplied to this execution.",
    }, tools=["report_aggregation", "recovery_checklist"])
