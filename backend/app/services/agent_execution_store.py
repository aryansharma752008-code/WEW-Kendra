"""Minimal SQLite persistence for redacted agent execution metadata."""

from contextlib import contextmanager
import sqlite3
import threading
from pathlib import Path
from typing import Any, Iterator
import uuid


_DB_PATH = Path(__file__).resolve().parents[2] / "data" / "agent_runs.sqlite3"
_LOCK = threading.Lock()


@contextmanager
def _connect() -> Iterator[sqlite3.Connection]:
    _DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(_DB_PATH, timeout=5)
    connection.row_factory = sqlite3.Row
    connection.execute("""
        CREATE TABLE IF NOT EXISTS agent_executions (
            execution_id TEXT PRIMARY KEY,
            agent_id TEXT NOT NULL,
            status TEXT NOT NULL,
            started_at TEXT NOT NULL,
            duration_ms INTEGER NOT NULL,
            tool_names TEXT NOT NULL,
            safe_summary TEXT NOT NULL
        )
    """)
    connection.execute("""
        CREATE TABLE IF NOT EXISTS workflow_executions (
            workflow_id TEXT PRIMARY KEY,
            status TEXT NOT NULL,
            started_at TEXT NOT NULL,
            duration_ms INTEGER NOT NULL,
            agent_ids TEXT NOT NULL,
            safe_summary TEXT NOT NULL
        )
    """)
    connection.commit()
    try:
        yield connection
    finally:
        connection.close()


def record(agent_id: str, status: str, started_at: str, duration_ms: int,
           tools: list[str], safe_summary: str) -> str:
    execution_id = str(uuid.uuid4())
    with _LOCK, _connect() as connection:
        connection.execute(
            "INSERT INTO agent_executions VALUES (?, ?, ?, ?, ?, ?, ?)",
            (execution_id, agent_id, status, started_at, duration_ms, ",".join(tools), safe_summary[:240]),
        )
        connection.commit()
    return execution_id


def history(agent_id: str, limit: int = 20) -> list[dict[str, Any]]:
    with _LOCK, _connect() as connection:
        rows = connection.execute(
            "SELECT execution_id, agent_id, status, started_at, duration_ms, tool_names, safe_summary "
            "FROM agent_executions WHERE agent_id=? ORDER BY started_at DESC LIMIT ?",
            (agent_id, limit),
        ).fetchall()
    return [
        {**dict(row), "tools_used": [name for name in row["tool_names"].split(",") if name]}
        for row in rows
    ]


def stats(agent_id: str) -> dict[str, Any]:
    with _LOCK, _connect() as connection:
        row = connection.execute(
            "SELECT COUNT(*) AS total, SUM(status='completed') AS succeeded, "
            "SUM(status!='completed') AS failed, MAX(started_at) AS last_execution "
            "FROM agent_executions WHERE agent_id=?",
            (agent_id,),
        ).fetchone()
    return {
        "total": row["total"] or 0,
        "succeeded": row["succeeded"] or 0,
        "failed": row["failed"] or 0,
        "last_execution": row["last_execution"],
    }


def record_workflow(workflow_id: str, status: str, started_at: str, duration_ms: int,
                    agent_ids: list[str], safe_summary: str) -> None:
    with _LOCK, _connect() as connection:
        connection.execute(
            "INSERT OR REPLACE INTO workflow_executions VALUES (?, ?, ?, ?, ?, ?)",
            (workflow_id, status, started_at, duration_ms, ",".join(agent_ids), safe_summary[:240]),
        )
        connection.commit()


def workflow_history(limit: int = 50) -> list[dict[str, Any]]:
    with _LOCK, _connect() as connection:
        rows = connection.execute(
            "SELECT workflow_id, status, started_at, duration_ms, agent_ids, safe_summary "
            "FROM workflow_executions ORDER BY started_at DESC LIMIT ?",
            (limit,),
        ).fetchall()
    return [
        {**dict(row), "agent_ids": [name for name in row["agent_ids"].split(",") if name]}
        for row in rows
    ]


def get_workflow(workflow_id: str) -> dict[str, Any] | None:
    with _LOCK, _connect() as connection:
        row = connection.execute(
            "SELECT workflow_id, status, started_at, duration_ms, agent_ids, safe_summary "
            "FROM workflow_executions WHERE workflow_id=?",
            (workflow_id,),
        ).fetchone()
    if row is None:
        return None
    return {**dict(row), "agent_ids": [name for name in row["agent_ids"].split(",") if name]}
