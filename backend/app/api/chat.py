"""Citizen assistant API route."""

from datetime import datetime, timezone
import math
from typing import Literal

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

from app.services.gemini_service import GeminiServiceError, generate_reply
from app.services.risk_service import assess_rainfall_risk
from app.services.warning_service import build_warnings
from app.services.weather_service import WeatherServiceError, fetch_weather


router = APIRouter(prefix="/api", tags=["chat"])
MAX_HISTORY_TURNS = 10


class ChatHistoryItem(BaseModel):
    model_config = ConfigDict(extra="forbid")

    role: Literal["user", "assistant"]
    content: str = Field(min_length=1, max_length=2000)

    @field_validator("content")
    @classmethod
    def content_must_not_be_blank(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("Conversation content cannot be blank.")
        return value


class ChatRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    message: str = Field(min_length=1, max_length=2000)
    latitude: float | None = Field(default=None, ge=-90, le=90)
    longitude: float | None = Field(default=None, ge=-180, le=180)
    language: Literal["en", "hi"] = "en"
    history: list[ChatHistoryItem] = Field(default_factory=list, max_length=MAX_HISTORY_TURNS)

    @field_validator("message")
    @classmethod
    def message_must_not_be_blank(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("Message cannot be blank.")
        return value

    @model_validator(mode="after")
    def coordinates_must_be_a_pair(self):
        if (self.latitude is None) != (self.longitude is None):
            raise ValueError("Latitude and longitude must be supplied together.")
        if self.latitude is not None and (not math.isfinite(self.latitude) or not math.isfinite(self.longitude)):
            raise ValueError("Latitude and longitude must be finite.")
        return self


class ChatResponse(BaseModel):
    success: bool
    reply: str
    language: Literal["en", "hi"]
    context_used: dict[str, bool]
    model: str
    timestamp: str


def _needs_weather_context(message: str) -> bool:
    return any(
        term in message.lower()
        for term in ("weather", "rain", "rainfall", "risk", "flood", "waterlog", "precipitation", "forecast", "warning", "alert")
    )


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    context: dict[str, object] = {
        "weather": None,
        "risk_assessment": None,
        "limitations": [
            "No weather or risk context was requested for this general question."
        ],
    }
    context_used = {"weather": False, "risk_assessment": False}

    if _needs_weather_context(request.message):
        if request.latitude is None or request.longitude is None:
            context["limitations"] = [
                "Coordinates were not supplied, so live weather and rainfall risk could not be retrieved."
            ]
        else:
            try:
                weather = await fetch_weather(request.latitude, request.longitude)
                context["weather"] = weather
                context_used["weather"] = True
                try:
                    context["risk_assessment"] = assess_rainfall_risk(weather)
                    context["warnings"] = build_warnings(weather, context["risk_assessment"])["warnings"]
                    context_used["risk_assessment"] = True
                except Exception:
                    context["limitations"] = ["The rainfall risk assessment was unavailable for the weather response."]
            except WeatherServiceError:
                context["limitations"] = [
                    "Live weather data is unavailable, so no current weather or rainfall risk was supplied."
                ]

    history = [item.model_dump() for item in request.history[-MAX_HISTORY_TURNS:]]
    try:
        reply, model = await generate_reply(request.message, request.language, history, context)
    except GeminiServiceError as exc:
        raise HTTPException(status_code=exc.status_code, detail=exc.detail) from exc

    return ChatResponse(
        success=True,
        reply=reply,
        language=request.language,
        context_used=context_used,
        model=model,
        timestamp=datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
    )
