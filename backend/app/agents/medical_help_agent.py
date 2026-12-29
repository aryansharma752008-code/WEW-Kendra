"""General flood health and safety guidance; no diagnosis or prescriptions."""

from typing import Any

from pydantic import BaseModel, ConfigDict, Field

from app.agents.common import result


class MedicalHelpInput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    question: str = Field(min_length=2, max_length=2000)
    location_id: str | None = None
    language: str = "en"


def run(payload: dict[str, Any]) -> dict[str, Any]:
    request = MedicalHelpInput.model_validate(payload)
    guidance = [
        "For immediate danger or a serious injury, contact emergency services in India at 112.",
        "Do not enter floodwater; it may hide hazards and may be contaminated.",
        "Use safe, treated drinking water and wash hands with clean water and soap when available.",
        "Seek professional medical care for injuries, breathing difficulty, severe illness, or concerning symptoms.",
    ]
    return result("medical-help", {
        "question": request.question,
        "general_guidance": guidance,
        "professional_care_needed": True,
        "diagnosis_provided": False,
        "simulated_resources": True,
        "limitation": "General educational safety information only; not a diagnosis or treatment plan.",
    }, tools=["verified_safety_guidance"])
