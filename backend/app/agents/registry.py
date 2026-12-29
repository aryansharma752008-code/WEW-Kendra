"""Registry for individually implemented, independently executable agents."""

from dataclasses import dataclass
import importlib
from typing import Any

from pydantic import BaseModel


@dataclass(frozen=True)
class AgentSpec:
    agent_id: str
    name: str
    description: str
    tools: tuple[str, ...]
    module: str


AGENTS = (
    AgentSpec("citizen-profile", "Citizen Profile Agent", "Profile and preparedness preference assessment.", ("profile validation", "preparedness assessment"), "citizen_profile_agent"),
    AgentSpec("user-guide", "User Guide Agent", "Step-by-step help for WEW Kendra features.", ("guide search", "internal navigation"), "user_guide_agent"),
    AgentSpec("assistant", "Assistant Agent", "Routes citizen intents to specialized agents.", ("intent routing", "delegation planning"), "assistant_agent"),
    AgentSpec("weather", "Weather Agent", "Retrieves synthetic current conditions and forecasts.", ("demo weather service", "rainfall analytics"), "weather_agent"),
    AgentSpec("flood-prediction", "Flood Prediction Agent", "Explainable synthetic flood and waterlogging risk.", ("demo environmental data", "risk engine"), "flood_prediction_agent"),
    AgentSpec("analytics-recovery", "Analytics and Recovery Agent", "Aggregates supplied incidents and recovery guidance.", ("incident aggregation", "recovery checklist"), "analytics_recovery_agent"),
    AgentSpec("medical-help", "Medical Help Agent", "General flood health and safety guidance.", ("safety guidance",), "medical_help_agent"),
    AgentSpec("report-verification", "Report Verification Agent", "Advisory report validation and duplicate checks.", ("field validation", "duplicate check"), "report_verification_agent"),
    AgentSpec("safe-route-planning", "Safe Route Planning Agent", "Dijkstra routing on a local scenario-aware demo graph.", ("local road graph", "Dijkstra", "scenario closures"), "safe_route_planning_agent"),
    AgentSpec("risk-assessment", "Risk Assessment Agent", "Separates environmental hazard, exposure, and vulnerability.", ("demo environmental data", "risk engine"), "risk_assessment_agent"),
    AgentSpec("notification", "Notification Agent", "Drafts threshold-based demo notifications without delivery.", ("risk threshold check", "preference check"), "notification_agent"),
    AgentSpec("resources", "Resources Agent", "Finds clearly labelled synthetic shelters and support points.", ("synthetic resource catalog",), "resources_agent"),
    AgentSpec("vision", "Vision Agent", "Analyzes uploaded flood and waterlogging images with Gemini multimodal tools.", ("image validation", "Gemini multimodal vision"), "vision_agent"),
    AgentSpec("citizen-chatbot", "Citizen Chatbot", "Answers general safety questions using local knowledge retrieval.", ("local knowledge search",), "citizen_chatbot"),
    AgentSpec("emergency-rescue", "Emergency Rescue Agent", "Coordinates demo emergency guidance without dispatch.", ("risk context", "resource guidance", "checklist"), "emergency_rescue_agent"),
)

_BY_ID = {agent.agent_id: agent for agent in AGENTS}


def _input_schema(agent: AgentSpec) -> dict[str, Any]:
    module = importlib.import_module(f"app.agents.{agent.module}")
    model = next(
        (
            candidate
            for candidate in vars(module).values()
            if isinstance(candidate, type)
            and issubclass(candidate, BaseModel)
            and candidate.__name__.endswith("Input")
        ),
        None,
    )
    return model.model_json_schema() if model is not None else {}


def describe(agent: AgentSpec) -> dict[str, Any]:
    is_vision = agent.agent_id == "vision"
    from app.services.agent_brain import gemini_status

    brain = gemini_status()
    return {
        "id": agent.agent_id,
        "name": agent.name,
        "description": agent.description,
        "tools": list(agent.tools),
        "module": f"app.agents.{agent.module}",
        "input_schema": _input_schema(agent),
        "brain": brain,
        "status": "provider_unavailable" if is_vision and not brain["configured"] else "operational",
        "status_note": (
            "Set GEMINI_API_KEY and upload an image to run visual analysis."
            if is_vision and not brain["configured"]
            else "Image analysis is sent to the configured Gemini provider."
            if is_vision
            else None
        ),
    }


def run_agent(agent_id: str, payload: dict[str, Any]) -> dict[str, Any]:
    spec = _BY_ID.get(agent_id)
    if spec is None:
        raise KeyError(agent_id)
    module = importlib.import_module(f"app.agents.{spec.module}")
    return module.run(payload)


async def run_agent_with_brain(agent_id: str, payload: dict[str, Any]) -> dict[str, Any]:
    from app.services.agent_brain import run_agent_with_brain as run_with_brain

    return await run_with_brain(agent_id, payload)


def get_agent(agent_id: str) -> AgentSpec | None:
    return _BY_ID.get(agent_id)
