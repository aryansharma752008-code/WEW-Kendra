"""Shared result helpers for the independently callable demo agents."""

from typing import Any

from app.services.demo_environment import build_environment


def environment(payload: dict[str, Any]) -> dict[str, Any]:
    return build_environment(
        location_id=payload.get("location_id"),
        name=payload.get("city") or payload.get("location"),
        latitude=payload.get("latitude"),
        longitude=payload.get("longitude"),
        scenario=payload.get("scenario", "moderate-rainfall"),
    )


def result(agent_id: str, data: Any, *, tools: list[str], sources: list[str] | None = None) -> dict[str, Any]:
    return {
        "agent_id": agent_id,
        "status": "completed",
        "result": data,
        "tools_used": tools,
        "data_sources": sources or ["WEW Kendra seeded synthetic demonstration data"],
        "is_demo": True,
    }
