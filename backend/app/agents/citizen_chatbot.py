"""Knowledge-base-grounded citizen conversation; separate from intent orchestration."""

from typing import Any

from pydantic import BaseModel, ConfigDict, Field

from app.agents.common import result


class CitizenChatbotInput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    message: str = Field(min_length=1, max_length=2000)
    history: list[dict[str, str]] = Field(default_factory=list, max_length=10)
    language: str = "en"


_PASSAGES = [
    ("floodwater", "Avoid walking or driving through floodwater. Depth and current can be difficult to judge, and hidden hazards may be present."),
    ("emergency", "For immediate danger in India, call 112. WEW Kendra is a demonstration and does not dispatch responders."),
    ("electricity", "Stay away from fallen wires and electrical equipment in wet areas. Report hazards to local authorities or the utility."),
    ("drinking water", "Use safe treated water. If water safety is uncertain, follow local public-health advice before drinking or preparing food."),
    ("after flood", "Return only when local authorities say it is safe. Avoid contaminated water and use protective footwear while cleaning."),
    ("preparedness", "Keep essential medicines, drinking water, a torch, charged phone, and important documents ready for an emergency."),
]


def run(payload: dict[str, Any]) -> dict[str, Any]:
    request = CitizenChatbotInput.model_validate(payload)
    message = request.message.casefold()
    scored = sorted(_PASSAGES, key=lambda passage: sum(term in message for term in passage[0].split()), reverse=True)
    selected = [passage for passage in scored if any(term in message for term in passage[0].split())][:3]
    answer = "I can help with general flood preparedness, but I need a more specific question." if not selected else " ".join(text for _, text in selected)
    return result("citizen-chatbot", {
        "answer": answer,
        "language": request.language,
        "retrieved_passages": [{"topic": topic, "text": text} for topic, text in selected],
        "provider": "local knowledge-base retrieval",
        "limitations": "General educational information; not an official alert or individualized professional advice.",
    }, tools=["local_knowledge_search"])
