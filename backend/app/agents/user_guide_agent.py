"""Website guide agent with actionable internal navigation."""

from typing import Any

from pydantic import BaseModel, ConfigDict, Field

from app.agents.common import result


class UserGuideInput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    question: str = Field(min_length=2, max_length=1000)


_GUIDES = [
    ("reports", "Submit an incident report", "Sign in, open Report an issue, add a category, description, and coordinates, then submit.", "report"),
    ("map", "Use the city risk map", "Open City map, search a catalog location, and inspect clearly labelled synthetic information.", "map"),
    ("scenarios", "Change a demo scenario", "Select a location and scenario on the overview to recalculate synthetic weather and risk indicators.", "overview"),
    ("assistant", "Ask the assistant", "Enter a question in AI assistant; a Gemini key is required for generated answers.", "assistant"),
    ("safety", "Emergency help", "For immediate danger in India call 112. This demonstration does not dispatch responders.", "overview"),
]


def run(payload: dict[str, Any]) -> dict[str, Any]:
    request = UserGuideInput.model_validate(payload)
    terms = set(request.question.casefold().split())
    scored = sorted(_GUIDES, key=lambda row: len(terms.intersection(set((row[1] + " " + row[2]).casefold().split()))), reverse=True)
    best = [row for row in scored if terms.intersection(set((row[1] + " " + row[2]).casefold().split()))][:3]
    return result("user-guide", {
        "guidance": [{"topic": title, "instructions": text, "view": view} for _, title, text, view in best],
        "matched": bool(best),
    }, tools=["website_guide_search"], sources=["WEW Kendra application guidance"])
