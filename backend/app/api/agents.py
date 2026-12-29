"""Agent catalog and individual execution routes."""

import logging
import time
from datetime import datetime, timezone
from typing import Any

from fastapi import APIRouter, HTTPException, Query
from pydantic import ValidationError

from app.agents.registry import AGENTS, describe, get_agent, run_agent_with_brain
from app.services.agent_execution_store import history, record, stats
from app.services.gemini_service import GeminiServiceError


logger = logging.getLogger(__name__)
router = APIRouter(prefix="/api/agents", tags=["agents"])


@router.get("")
def list_agents():
    return {"agents": [{**describe(spec), "statistics": stats(spec.agent_id)} for spec in AGENTS]}


@router.get("/{agent_id}/status")
def agent_status(agent_id: str):
    spec = get_agent(agent_id)
    if spec is None:
        raise HTTPException(status_code=404, detail="Agent not found.")
    return {**describe(spec), "statistics": stats(agent_id)}


@router.get("/{agent_id}/history")
def agent_history(agent_id: str, limit: int = Query(20, ge=1, le=100)):
    if get_agent(agent_id) is None:
        raise HTTPException(status_code=404, detail="Agent not found.")
    return {"agent_id": agent_id, "executions": history(agent_id, limit)}


@router.get("/{agent_id}")
def agent_details(agent_id: str):
    spec = get_agent(agent_id)
    if spec is None:
        raise HTTPException(status_code=404, detail="Agent not found.")
    return {**describe(spec), "statistics": stats(agent_id)}


@router.post("/{agent_id}/run")
async def execute_agent(agent_id: str, payload: dict[str, Any]):
    spec = get_agent(agent_id)
    if spec is None:
        raise HTTPException(status_code=404, detail="Agent not found.")
    started = datetime.now(timezone.utc).isoformat()
    start_clock = time.perf_counter()
    status = "failed"
    output: dict[str, Any] = {}
    try:
        output = await run_agent_with_brain(agent_id, payload)
        status = output.get("status", "completed")
        if status == "unavailable":
            raise HTTPException(status_code=503, detail=output.get("error", "Agent provider is unavailable."))
        if status == "failed":
            raise HTTPException(status_code=422, detail=output.get("error", "Agent could not process this input."))
    except ValidationError as exc:
        output = {"status": "invalid_input", "error": "Agent input validation failed."}
        raise HTTPException(status_code=422, detail=exc.errors(include_url=False)) from exc
    except GeminiServiceError as exc:
        output = {"status": "failed", "error": exc.detail}
        raise HTTPException(status_code=exc.status_code, detail=exc.detail) from exc
    except HTTPException:
        raise
    except (ValueError, KeyError) as exc:
        output = {"status": "invalid_input", "error": str(exc)}
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    except Exception as exc:
        logger.exception("Agent execution failed for %s (%s).", agent_id, type(exc).__name__)
        output = {"status": "failed", "error": "Agent execution failed."}
        raise HTTPException(status_code=500, detail="Agent execution failed.") from exc
    finally:
        duration_ms = round((time.perf_counter() - start_clock) * 1000)
        summary = "Agent execution completed." if status == "completed" else "Agent execution did not complete."
        try:
            execution_id = record(
                agent_id,
                status,
                started,
                duration_ms,
                output.get("tools_used", []),
                summary,
            )
        except Exception:
            logger.exception("Could not persist agent execution metadata for %s.", agent_id)
            if status == "completed":
                raise HTTPException(status_code=503, detail="Agent result could not be recorded.") from None
    return {
        "execution_id": execution_id,
        "started_at": started,
        "duration_ms": duration_ms,
        **output,
    }
