"""Validate image bytes before handing them to the configured vision model."""

import base64
import binascii
from typing import Any

from pydantic import BaseModel, ConfigDict, Field

from app.agents.common import result


class VisionInput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    filename: str = Field(min_length=1, max_length=255)
    content_type: str = Field(pattern="^(image/jpeg|image/png|image/webp)$")
    size_bytes: int = Field(gt=0, le=5 * 1024 * 1024)
    image_base64: str | None = Field(default=None, max_length=7_000_000)


def run(payload: dict[str, Any]) -> dict[str, Any]:
    request = VisionInput.model_validate(payload)
    if not request.image_base64:
        return {
            "agent_id": "vision",
            "status": "unavailable",
            "error": "Upload an image before running the Vision Agent.",
            "tools_used": ["file_metadata_validation"],
        }
    try:
        image = base64.b64decode(request.image_base64, validate=True)
    except (binascii.Error, ValueError) as exc:
        raise ValueError("The image data is not valid base64.") from exc
    if not image or len(image) != request.size_bytes:
        raise ValueError("Image byte count does not match the declared size.")
    if len(image) > 5 * 1024 * 1024:
        raise ValueError("Images must be no larger than 5 MiB.")

    signatures = {
        "image/jpeg": image.startswith(b"\xff\xd8\xff"),
        "image/png": image.startswith(b"\x89PNG\r\n\x1a\n"),
        "image/webp": image.startswith(b"RIFF") and image[8:12] == b"WEBP",
    }
    if not signatures[request.content_type]:
        raise ValueError("Image content does not match its declared MIME type.")

    return result(
        "vision",
        {
            "filename": request.filename,
            "content_type": request.content_type,
            "size_bytes": request.size_bytes,
            "analysis": "Image accepted for Gemini visual analysis.",
        },
        tools=["file_metadata_validation", "gemini_multimodal_vision"],
        sources=["Citizen-supplied image"],
    )
