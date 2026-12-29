"""Synthetic, explicitly labelled resource directory agent."""

from typing import Any

from pydantic import BaseModel, ConfigDict, Field

from app.agents.common import environment, result


class ResourcesInput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    location_id: str | None = None
    city: str | None = None
    category: str | None = Field(default=None, max_length=40)


def run(payload: dict[str, Any]) -> dict[str, Any]:
    request = ResourcesInput.model_validate(payload)
    env = environment({"location_id": request.location_id, "city": request.city, "scenario": "normal"})
    lat, lon = env["location"]["latitude"], env["location"]["longitude"]
    resources = [
        {"id": "demo-shelter-01", "name": f"Demo Community Shelter · {env['location']['name']}", "category": "shelter",
         "latitude": lat + 0.012, "longitude": lon + 0.009, "capacity": 120, "availability": "simulated_available", "accessibility": "step-free entrance (demo)"},
        {"id": "demo-medical-01", "name": f"Demo Medical Support Point · {env['location']['name']}", "category": "medical",
         "latitude": lat - 0.009, "longitude": lon + 0.014, "capacity": 35, "availability": "simulated_limited", "accessibility": "synthetic resource"},
        {"id": "demo-relief-01", "name": f"Demo Food and Water Point · {env['location']['name']}", "category": "food_water",
         "latitude": lat + 0.004, "longitude": lon - 0.013, "capacity": 80, "availability": "simulated_available", "accessibility": "synthetic resource"},
    ]
    if request.category:
        resources = [resource for resource in resources if resource["category"] == request.category]
    return result("resources", {
        "location": env["location"],
        "results": resources,
        "notice": "Names, coordinates, capacities, and availability are synthetic and not real facilities.",
    }, tools=["synthetic_resource_catalog"])
