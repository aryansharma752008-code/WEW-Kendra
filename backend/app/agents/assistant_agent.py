"""Assistant intent routing; specialized work is delegated by the orchestrator."""

from typing import Any

from pydantic import BaseModel, ConfigDict, Field

from app.agents.common import result


class AssistantInput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    message: str = Field(min_length=1, max_length=2000)
    location_id: str | None = None
    scenario: str = "moderate-rainfall"
    language: str = "en"


_ROUTES = {
    "weather": ("weather", "flood-prediction"),
    "rain": ("weather", "flood-prediction", "risk-assessment"),
    "flood": ("flood-prediction", "risk-assessment"),
    "risk": ("risk-assessment",),
    "route": ("safe-route-planning",),
    "shelter": ("resources", "safe-route-planning"),
    "medical": ("medical-help",),
    "health": ("medical-help",),
    "report": ("report-verification",),
    "emergency": ("emergency-rescue", "risk-assessment", "resources"),
    "recovery": ("analytics-recovery", "resources"),
    "prepare": ("citizen-profile", "weather", "risk-assessment"),
    "help": ("user-guide",),
}


def run(payload: dict[str, Any]) -> dict[str, Any]:
    request = AssistantInput.model_validate(payload)
    message = request.message.casefold()
    targets = list(dict.fromkeys(agent for term, agents in _ROUTES.items() if term in message for agent in agents))
    if not targets:
        targets = ["citizen-chatbot"]
    return result("assistant", {
        "intent": "specialized_request" if targets != ["citizen-chatbot"] else "general_question",
        "selected_agents": targets,
        "delegation_required": True,
        "language": request.language,
        "scenario": request.scenario,
        "explanation": "Routing only; selected specialized agents must execute to produce their results.",
    }, tools=["intent_router"])
