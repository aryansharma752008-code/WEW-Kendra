"""Bounded LangGraph supervisor with one-pass parallel specialized agent nodes."""

import asyncio
from datetime import datetime, timezone
import operator
from typing import Annotated, Any, TypedDict
import uuid

from langgraph.graph import END, START, StateGraph

from app.agents.registry import AGENTS, run_agent_with_brain
from app.services.gemini_service import GeminiServiceError


WORKFLOW_TIMEOUT_SECONDS = 80


class WorkflowState(TypedDict, total=False):
    workflow_id: str
    user_id: int | None
    user_message: str
    location_id: str | None
    language: str
    scenario: str
    requested_agents: list[str]
    selected_agents: list[str]
    agent_results: Annotated[list[dict[str, Any]], operator.add]
    tool_results: Annotated[list[dict[str, Any]], operator.add]
    errors: Annotated[list[dict[str, str]], operator.add]
    execution_status: str
    final_response: dict[str, Any]
    started_at: str


_AGENT_IDS = {spec.agent_id for spec in AGENTS}


def _input_for(agent_id: str, state: WorkflowState) -> dict[str, Any]:
    context: dict[str, Any] = {
        "location_id": state.get("location_id") or "delhi",
        "scenario": state.get("scenario", "moderate-rainfall"),
    }
    message = state.get("user_message", "")
    if agent_id == "assistant":
        return {**context, "message": message}
    if agent_id in {"weather", "flood-prediction", "risk-assessment", "notification"}:
        return context
    if agent_id == "safe-route-planning":
        return {**context, "location_id": state.get("location_id") or "delhi", "destination": "shelter"}
    if agent_id == "medical-help":
        return {"question": message, "location_id": state.get("location_id"), "language": state.get("language", "en")}
    if agent_id == "citizen-chatbot":
        return {"message": message, "language": state.get("language", "en")}
    if agent_id == "emergency-rescue":
        return {"request": message, **context}
    if agent_id == "user-guide":
        return {"question": message}
    if agent_id == "citizen-profile":
        return {"preferences": {}, "saved_locations": [state["location_id"]] if state.get("location_id") else []}
    if agent_id == "resources":
        return {"location_id": state.get("location_id")}
    if agent_id == "analytics-recovery":
        return {"reports": [], "location": state.get("location_id")}
    if agent_id == "report-verification":
        return {"report": {}}
    if agent_id == "vision":
        return {"filename": "not-provided", "content_type": "image/jpeg", "size_bytes": 1}
    return context


async def _supervisor(state: WorkflowState) -> dict[str, Any]:
    assistant_result = await run_agent_with_brain("assistant", {
        "message": state["user_message"],
        "location_id": state.get("location_id"),
        "scenario": state.get("scenario", "moderate-rainfall"),
        "language": state.get("language", "en"),
    })
    requested = state.get("requested_agents") or []
    if not requested:
        if assistant_result.get("ai_brain", {}).get("provider") == "gemini":
            requested = assistant_result.get("ai_brain", {}).get("selected_agents", [])
            if not requested:
                raise GeminiServiceError(502, "Gemini did not select a specialist for this workflow.")
        else:
            requested = assistant_result["result"]["selected_agents"]
    invalid = [agent_id for agent_id in requested if agent_id not in _AGENT_IDS or agent_id == "assistant"]
    if invalid:
        return {
            "selected_agents": [],
            "agent_results": [assistant_result],
            "errors": [{"agent_id": "supervisor", "error": f"Unknown or non-runnable agent ID: {invalid[0]}"}],
            "execution_status": "failed",
        }
    selected = list(dict.fromkeys(requested))[:5]
    return {
        "selected_agents": selected,
        "agent_results": [assistant_result],
        "tool_results": [{"tool": "intent_router", "status": "completed"}],
        "execution_status": "running",
    }


def _agent_node(agent_id: str):
    async def execute(state: WorkflowState) -> dict[str, Any]:
        try:
            output = await run_agent_with_brain(agent_id, _input_for(agent_id, state))
            if output.get("status") != "completed":
                return {
                    "agent_results": [output],
                    "errors": [{"agent_id": agent_id, "error": output.get("error", "Agent did not complete.")}],
                }
            return {
                "agent_results": [output],
                "tool_results": [{"agent_id": agent_id, "tools": output.get("tools_used", [])}],
            }
        except GeminiServiceError as exc:
            return {
                "agent_results": [{"agent_id": agent_id, "status": "failed"}],
                "errors": [{"agent_id": agent_id, "error": exc.detail}],
            }
        except Exception as exc:
            return {
                "agent_results": [{"agent_id": agent_id, "status": "failed"}],
                "errors": [{"agent_id": agent_id, "error": f"Execution failed ({type(exc).__name__})."}],
            }
    return execute


def _dispatch(state: WorkflowState) -> list[str]:
    return state.get("selected_agents", []) or ["aggregate"]


def _aggregate(state: WorkflowState) -> dict[str, Any]:
    results = state.get("agent_results", [])
    failures = state.get("errors", [])
    status = "failed" if failures and not any(item.get("status") == "completed" for item in results) else (
        "partial" if failures else "completed"
    )
    return {
        "execution_status": status,
        "final_response": {
            "status": status,
            "workflow_id": state["workflow_id"],
            "agent_results": results,
            "errors": failures,
            "human_confirmation_required_for_actions": True,
            "note": "The workflow performs no dispatch, public alert publication, or consequential profile/report updates.",
        },
    }


_builder = StateGraph(WorkflowState)
_builder.add_node("supervisor", _supervisor)
_builder.add_node("aggregate", _aggregate)
for _spec in AGENTS:
    if _spec.agent_id != "assistant":
        _builder.add_node(_spec.agent_id, _agent_node(_spec.agent_id))
_builder.add_edge(START, "supervisor")
_builder.add_conditional_edges(
    "supervisor",
    _dispatch,
    {**{agent_id: agent_id for agent_id in _AGENT_IDS if agent_id != "assistant"}, "aggregate": "aggregate"},
)
for _spec in AGENTS:
    if _spec.agent_id != "assistant":
        _builder.add_edge(_spec.agent_id, "aggregate")
_builder.add_edge("aggregate", END)
_WORKFLOW = _builder.compile()


async def run_workflow(*, message: str, location_id: str | None = None, scenario: str = "moderate-rainfall",
                       language: str = "en", requested_agents: list[str] | None = None,
                       user_id: int | None = None) -> dict[str, Any]:
    started_at = datetime.now(timezone.utc).isoformat()
    workflow_id = str(uuid.uuid4())
    state: WorkflowState = {
        "workflow_id": workflow_id,
        "user_id": user_id,
        "user_message": message,
        "location_id": location_id,
        "language": language,
        "scenario": scenario,
        "requested_agents": requested_agents or [],
        "agent_results": [],
        "tool_results": [],
        "errors": [],
        "started_at": started_at,
    }
    output = await asyncio.wait_for(_WORKFLOW.ainvoke(state), timeout=WORKFLOW_TIMEOUT_SECONDS)
    return {
        **output["final_response"],
        "started_at": started_at,
        "selected_agents": output.get("selected_agents", []),
        "tool_results": output.get("tool_results", []),
        "duration_ms": round((datetime.now(timezone.utc) - datetime.fromisoformat(started_at)).total_seconds() * 1000),
    }
