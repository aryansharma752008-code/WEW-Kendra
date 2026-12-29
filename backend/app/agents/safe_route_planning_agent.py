"""Scenario-aware local demonstration route planner using Dijkstra's algorithm."""

from typing import Any

import networkx as nx
from pydantic import BaseModel, ConfigDict, Field, field_validator

from app.agents.common import result
from app.services.demo_environment import SCENARIOS, resolve_location


class SafeRouteInput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    location_id: str = Field(min_length=2, max_length=80)
    destination: str = Field(default="shelter", pattern="^shelter$")
    scenario: str = "moderate-rainfall"
    preference: str = "lower-risk"

    @field_validator("scenario")
    @classmethod
    def known_scenario(cls, value: str) -> str:
        if value not in SCENARIOS:
            raise ValueError("Select a supported synthetic scenario.")
        return value


def _route(start: str, goal: str, edges: dict[str, list[tuple[str, float, int, bool]]],
           preference: str) -> tuple[list[str], float, int, float] | None:
    graph = nx.DiGraph()
    for source, connections in edges.items():
        for destination, distance, risk, closed in connections:
            if not closed:
                graph.add_edge(source, destination, distance=distance, risk=risk,
                               weight=distance * (1 + risk / 45))
    try:
        path = nx.shortest_path(graph, start, goal, weight="distance" if preference == "shortest" else "weight", method="dijkstra")
    except (nx.NetworkXNoPath, nx.NodeNotFound):
        return None
    weighted_cost = sum(graph[left][right]["weight"] for left, right in zip(path, path[1:]))
    distance = sum(graph[left][right]["distance"] for left, right in zip(path, path[1:]))
    risk_total = sum(graph[left][right]["risk"] for left, right in zip(path, path[1:]))
    return path, weighted_cost, risk_total, distance


def run(payload: dict[str, Any]) -> dict[str, Any]:
    request = SafeRouteInput.model_validate(payload)
    origin = resolve_location(location_id=request.location_id)
    severe = request.scenario in {"extreme-rainfall", "flash-flood", "widespread-flooding", "emergency-evacuation"}
    medium = request.scenario in {"heavy-rainfall", "river-overflow", "urban-waterlogging"}
    risk = 82 if severe else 48 if medium else 16
    edges = {
        "start": [("junction-west", 1.4, risk + 5, severe), ("junction-east", 1.8, risk - 8, False)],
        "junction-west": [("start", 1.4, risk + 5, severe), ("shelter", 2.2, risk + 12, medium)],
        "junction-east": [("start", 1.8, risk - 8, False), ("shelter", 2.8, risk - 10, False)],
        "shelter": [("junction-west", 2.2, risk + 12, medium), ("junction-east", 2.8, risk - 10, False)],
    }
    found = _route("start", "shelter", edges, request.preference)
    if found is None:
        return result("safe-route-planning", {
            "route_available": False,
            "reason": "No connected route remains open in this hypothetical demo graph.",
        }, tools=["local_road_graph", "scenario_closures", "dijkstra"])
    path, weighted_cost, total_risk, route_distance = found
    other_preference = "shortest" if request.preference == "lower-risk" else "lower-risk"
    alternative = _route("start", "shelter", edges, other_preference)
    coordinates = [
        [origin["longitude"], origin["latitude"]],
        [origin["longitude"] + 0.015, origin["latitude"] + 0.008],
        [origin["longitude"] + 0.031, origin["latitude"] + 0.006],
    ]
    return result("safe-route-planning", {
        "route_available": True,
        "destination": request.destination,
        "preference": request.preference,
        "route_nodes": path,
        "distance_km": round(route_distance, 1),
        "risk_score": min(100, round(total_risk / max(1, len(path) - 1))),
        "weighted_route_cost": round(weighted_cost, 2),
        "closed_segments_avoided": int(severe) + int(medium),
        "alternative_routes": [] if alternative is None or alternative[0] == path else [{
            "preference": other_preference,
            "route_nodes": alternative[0],
            "distance_km": round(alternative[3], 1),
            "risk_score": min(100, round(alternative[2] / max(1, len(alternative[0]) - 1))),
        }],
        "geometry": {"type": "LineString", "coordinates": coordinates},
        "travel_warning": "Synthetic route only; do not rely on it for real travel or evacuation.",
    }, tools=["local_road_graph", "scenario_closures", "dijkstra"])
