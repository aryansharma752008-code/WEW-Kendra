"""Stateless scenario selection and numerical simulation endpoints."""

from typing import Annotated

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, ConfigDict, Field

from app.agents.registry import run_agent_with_brain
from app.services.gemini_service import GeminiServiceError
from app.services.demo_environment import SCENARIOS, build_environment, list_scenarios, risk_assessment


router = APIRouter(tags=["scenarios", "simulation"])


class ScenarioSelection(BaseModel):
    model_config = ConfigDict(extra="forbid")
    location_id: str | None = Field(default=None, min_length=2, max_length=80)
    city: str | None = Field(default=None, min_length=2, max_length=160)
    scenario: str = Field(default="moderate-rainfall", min_length=2, max_length=40)


class SimulationInput(ScenarioSelection):
    rainfall_intensity_mm_h: float | None = Field(default=None, ge=0, le=100, allow_inf_nan=False)
    cumulative_rainfall_mm: float | None = Field(default=None, ge=0, le=500, allow_inf_nan=False)
    forecast_rainfall_mm: float | None = Field(default=None, ge=0, le=500, allow_inf_nan=False)
    drainage_capacity: float | None = Field(default=None, ge=0, le=1, allow_inf_nan=False)
    drainage_blockage: float | None = Field(default=None, ge=0, le=1, allow_inf_nan=False)
    soil_saturation: float | None = Field(default=None, ge=0, le=1, allow_inf_nan=False)
    river_water_level: float | None = Field(default=None, ge=0, le=1, allow_inf_nan=False)
    elevation_vulnerability: float | None = Field(default=None, ge=0, le=1, allow_inf_nan=False)
    surface_runoff: float | None = Field(default=None, ge=0, le=1, allow_inf_nan=False)
    population_exposure: float | None = Field(default=None, ge=0, le=1, allow_inf_nan=False)
    infrastructure_vulnerability: float | None = Field(default=None, ge=0, le=1, allow_inf_nan=False)


class RoutePlanInput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    location_id: str = Field(min_length=2, max_length=80)
    destination: str = Field(default="shelter", pattern="^shelter$")
    scenario: str = Field(default="moderate-rainfall", min_length=2, max_length=40)
    preference: str = Field(default="lower-risk", pattern="^(lower-risk|shortest)$")


def _environment(payload: ScenarioSelection) -> dict:
    try:
        return build_environment(location_id=payload.location_id, name=payload.city, scenario=payload.scenario)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc


@router.get("/api/scenarios")
def scenarios():
    return {"results": list_scenarios(), "data_type": "synthetic_demonstration_scenarios"}


@router.get("/api/scenarios/{scenario_id}")
def scenario_details(scenario_id: str):
    if scenario_id not in SCENARIOS:
        raise HTTPException(status_code=404, detail="Demo scenario not found.")
    return {"id": scenario_id, **SCENARIOS[scenario_id], "data_type": "synthetic_demonstration_scenario"}


@router.post("/api/scenarios/select")
def select_scenario(payload: ScenarioSelection):
    return _environment(payload)


@router.post("/api/simulation/run")
def run_simulation(payload: SimulationInput):
    environment = _environment(payload)
    features = dict(environment["environment"])
    for key in (
        "rainfall_intensity_mm_h", "cumulative_rainfall_mm", "forecast_rainfall_mm",
        "drainage_capacity", "drainage_blockage", "soil_saturation", "river_water_level",
        "elevation_vulnerability", "surface_runoff", "population_exposure",
        "infrastructure_vulnerability",
    ):
        value = getattr(payload, key)
        if value is not None:
            features[key] = value
    environment["environment"] = features
    environment["risk_assessment"] = risk_assessment(features)
    environment["simulation"] = {
        "hypothetical": True,
        "inputs_overridden": [key for key in features if getattr(payload, key, None) is not None],
    }
    return environment


@router.post("/api/simulation/compare")
def compare_simulations(payloads: Annotated[list[SimulationInput], Field(min_length=2, max_length=2)]):
    results = [run_simulation(payload) for payload in payloads]
    return {
        "hypothetical": True,
        "results": results,
        "comparison": [
            {"scenario": result["scenario"], "risk_category": result["risk_assessment"]["risk_category"],
             "combined_risk_score": result["risk_assessment"]["combined_risk_score"]}
            for result in results
        ],
    }


@router.post("/api/routes/plan")
async def plan_route(payload: RoutePlanInput):
    try:
        return await run_agent_with_brain("safe-route-planning", payload.model_dump())
    except GeminiServiceError as exc:
        raise HTTPException(status_code=exc.status_code, detail=exc.detail) from exc
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
