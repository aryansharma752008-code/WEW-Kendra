"""LangGraph workflow execution and redacted workflow history."""

import asyncio
import logging
import time

from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel, ConfigDict, Field

from app.agents.registry import get_agent
from app.orchestration.workflows import run_workflow
from app.services.agent_execution_store import get_workflow, record_workflow, workflow_history
from app.services.gemini_service import GeminiServiceError


logger = logging.getLogger(__name__)
router = APIRouter(prefix="/api/workflows", tags=["workflows"])


class WorkflowRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    message: str = Field(min_length=1, max_length=2000)
    location_id: str | None = Field(default="delhi", min_length=2, max_length=80)
    scenario: str = Field(default="moderate-rainfall", min_length=2, max_length=40)
    language: str = Field(default="en", min_length=2, max_length=10)
    requested_agents: list[str] = Field(default_factory=list, max_length=5)


@router.post("/run")
async def execute_workflow(payload: WorkflowRequest):
    if any(get_agent(agent_id) is None or agent_id == "assistant" for agent_id in payload.requested_agents):
        raise HTTPException(status_code=422, detail="One or more requested agents are not runnable.")
    started_clock = time.perf_counter()
    try:
        output = await run_workflow(**payload.model_dump())
    except asyncio.TimeoutError as exc:
        raise HTTPException(status_code=504, detail="Multi-agent workflow exceeded its 80-second execution bound.") from exc
    except GeminiServiceError as exc:
        raise HTTPException(status_code=exc.status_code, detail=exc.detail) from exc
    except Exception as exc:
        logger.exception("Workflow execution failed (%s).", type(exc).__name__)
        raise HTTPException(status_code=500, detail="Multi-agent workflow failed.") from exc
    duration_ms = round((time.perf_counter() - started_clock) * 1000)
    agent_ids = output.get("selected_agents", [])
    safe_status = output.get("status", "failed")
    try:
        record_workflow(
            output["workflow_id"], safe_status, output["started_at"], duration_ms,
            agent_ids, f"Workflow {safe_status}; {len(agent_ids)} specialized agent(s) selected.",
        )
    except Exception as exc:
        logger.exception("Could not persist workflow metadata (%s).", type(exc).__name__)
        raise HTTPException(status_code=503, detail="Workflow completed but its execution record could not be saved.") from exc
    return output


@router.get("")
def list_workflows(limit: int = Query(50, ge=1, le=100)):
    return {"workflows": workflow_history(limit)}


@router.get("/{workflow_id}")
def workflow_details(workflow_id: str):
    workflow = get_workflow(workflow_id)
    if workflow is None:
        raise HTTPException(status_code=404, detail="Workflow not found.")
    return workflow


@router.post("/{workflow_id}/cancel")
def cancel_workflow(workflow_id: str):
    workflow = get_workflow(workflow_id)
    if workflow is None:
        raise HTTPException(status_code=404, detail="Workflow not found.")
    raise HTTPException(status_code=409, detail="Workflows run synchronously and cannot be cancelled after completion.")
