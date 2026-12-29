"""Reproducible, explicitly synthetic environmental profiles for the demo."""

from __future__ import annotations

from datetime import datetime, timedelta, timezone
import math
import re
from typing import Any


_LOCATIONS = [
    ("delhi", "Delhi", "New Delhi", "Delhi", 28.6139, 77.2090),
    ("mumbai", "Maharashtra", "Mumbai City", "Mumbai", 19.0760, 72.8777),
    ("chennai", "Tamil Nadu", "Chennai", "Chennai", 13.0827, 80.2707),
    ("kolkata", "West Bengal", "Kolkata", "Kolkata", 22.5726, 88.3639),
    ("bengaluru", "Karnataka", "Bengaluru Urban", "Bengaluru", 12.9716, 77.5946),
    ("hyderabad", "Telangana", "Hyderabad", "Hyderabad", 17.3850, 78.4867),
    ("pune", "Maharashtra", "Pune", "Pune", 18.5204, 73.8567),
    ("ahmedabad", "Gujarat", "Ahmedabad", "Ahmedabad", 23.0225, 72.5714),
    ("surat", "Gujarat", "Surat", "Surat", 21.1702, 72.8311),
    ("guwahati", "Assam", "Kamrup Metropolitan", "Guwahati", 26.1445, 91.7362),
    ("patna", "Bihar", "Patna", "Patna", 25.5941, 85.1376),
    ("lucknow", "Uttar Pradesh", "Lucknow", "Lucknow", 26.8467, 80.9462),
    ("kanpur", "Uttar Pradesh", "Kanpur Nagar", "Kanpur", 26.4499, 80.3319),
    ("agra", "Uttar Pradesh", "Agra", "Agra", 27.1767, 78.0081),
    ("aligarh", "Uttar Pradesh", "Aligarh", "Aligarh", 27.8974, 78.0880),
    ("mathura", "Uttar Pradesh", "Mathura", "Mathura", 27.4924, 77.6737),
    ("varanasi", "Uttar Pradesh", "Varanasi", "Varanasi", 25.3176, 82.9739),
    ("prayagraj", "Uttar Pradesh", "Prayagraj", "Prayagraj", 25.4358, 81.8463),
    ("jaipur", "Rajasthan", "Jaipur", "Jaipur", 26.9124, 75.7873),
    ("kochi", "Kerala", "Ernakulam", "Kochi", 9.9312, 76.2673),
    ("bhubaneswar", "Odisha", "Khordha", "Bhubaneswar", 20.2961, 85.8245),
    ("chandigarh", "Chandigarh", "Chandigarh", "Chandigarh", 30.7333, 76.7794),
    ("dehradun", "Uttarakhand", "Dehradun", "Dehradun", 30.3165, 78.0322),
    ("srinagar", "Jammu and Kashmir", "Srinagar", "Srinagar", 34.0837, 74.7973),
    ("shimla", "Himachal Pradesh", "Shimla", "Shimla", 31.1048, 77.1734),
    ("amaravati", "Andhra Pradesh", "Guntur", "Amaravati", 16.5062, 80.6480),
    ("itanagar", "Arunachal Pradesh", "Papum Pare", "Itanagar", 27.0844, 93.6053),
    ("raipur", "Chhattisgarh", "Raipur", "Raipur", 21.2514, 81.6296),
    ("panaji", "Goa", "North Goa", "Panaji", 15.4909, 73.8278),
    ("gurugram", "Haryana", "Gurugram", "Gurugram", 28.4595, 77.0266),
    ("ranchi", "Jharkhand", "Ranchi", "Ranchi", 23.3441, 85.3096),
    ("imphal", "Manipur", "Imphal West", "Imphal", 24.8170, 93.9368),
    ("shillong", "Meghalaya", "East Khasi Hills", "Shillong", 25.5788, 91.8933),
    ("aizawl", "Mizoram", "Aizawl", "Aizawl", 23.7271, 92.7176),
    ("kohima", "Nagaland", "Kohima", "Kohima", 25.6751, 94.1086),
    ("bhopal", "Madhya Pradesh", "Bhopal", "Bhopal", 23.2599, 77.4126),
    ("mumbai-rural", "Maharashtra", "Thane", "Thane", 19.2183, 72.9781),
    ("kohima-rural", "Nagaland", "Dimapur", "Dimapur", 25.9044, 93.7267),
    ("gangtok", "Sikkim", "East Sikkim", "Gangtok", 27.3389, 88.6065),
    ("agartala", "Tripura", "West Tripura", "Agartala", 23.8315, 91.2868),
    ("dehradun-rural", "Uttarakhand", "Haridwar", "Haridwar", 29.9457, 78.1642),
    ("silvassa", "Dadra and Nagar Haveli and Daman and Diu", "Dadra and Nagar Haveli", "Silvassa", 20.2766, 73.0083),
    ("leh", "Ladakh", "Leh", "Leh", 34.1526, 77.5771),
    ("kavaratti", "Lakshadweep", "Lakshadweep", "Kavaratti", 10.5667, 72.6417),
    ("port-blair", "Andaman and Nicobar Islands", "South Andaman", "Port Blair", 11.6234, 92.7265),
    ("puducherry", "Puducherry", "Puducherry", "Puducherry", 11.9416, 79.8083),
]

SCENARIOS = {
    "normal": {"label": "Normal weather", "rain": 0.0, "river": 0.20, "blockage": 0.12},
    "light-rainfall": {"label": "Light rainfall", "rain": 4.0, "river": 0.28, "blockage": 0.12},
    "moderate-rainfall": {"label": "Moderate rainfall", "rain": 12.0, "river": 0.42, "blockage": 0.18},
    "heavy-rainfall": {"label": "Heavy rainfall", "rain": 27.0, "river": 0.63, "blockage": 0.25},
    "extreme-rainfall": {"label": "Extreme rainfall", "rain": 48.0, "river": 0.78, "blockage": 0.32},
    "urban-waterlogging": {"label": "Urban waterlogging", "rain": 18.0, "river": 0.40, "blockage": 0.72},
    "drainage-blockage": {"label": "Drainage blockage", "rain": 9.0, "river": 0.32, "blockage": 0.88},
    "river-overflow": {"label": "River overflow", "rain": 14.0, "river": 0.96, "blockage": 0.24},
    "flash-flood": {"label": "Flash flood", "rain": 42.0, "river": 0.77, "blockage": 0.55},
    "widespread-flooding": {"label": "Widespread flooding", "rain": 38.0, "river": 0.91, "blockage": 0.60},
    "road-closure": {"label": "Road closure", "rain": 16.0, "river": 0.52, "blockage": 0.38},
    "emergency-evacuation": {"label": "Emergency evacuation", "rain": 34.0, "river": 0.84, "blockage": 0.46},
    "post-flood-recovery": {"label": "Post-flood recovery", "rain": 0.0, "river": 0.38, "blockage": 0.22},
}


def _slug(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")


def locations() -> list[dict[str, Any]]:
    return [
        {"id": row[0], "name": row[3], "city": row[3], "state": row[1], "district": row[2],
         "latitude": row[4], "longitude": row[5], "country": "India", "data_source": "Synthetic local demo catalog"}
        for row in _LOCATIONS
    ]


def search_locations(query: str, limit: int = 10) -> list[dict[str, Any]]:
    needle = query.casefold().strip()
    matches = [
        location for location in locations()
        if needle in location["name"].casefold()
        or needle in location["state"].casefold()
        or needle in location["district"].casefold()
    ]
    return matches[:limit]


def resolve_location(*, location_id: str | None = None, name: str | None = None,
                     latitude: float | None = None, longitude: float | None = None) -> dict[str, Any]:
    catalog = locations()
    if location_id:
        for location in catalog:
            if location["id"] == location_id.casefold():
                return location
    if name:
        normalized = name.casefold().strip()
        for location in catalog:
            if normalized in (location["name"].casefold(), location["id"], location["district"].casefold()):
                return location
    if latitude is not None and longitude is not None:
        return min(catalog, key=lambda item: (item["latitude"] - latitude) ** 2 + (item["longitude"] - longitude) ** 2)
    raise ValueError("Select a location from the local Indian demo catalog.")


def _seed(location: dict[str, Any]) -> int:
    return sum((index + 1) * byte for index, byte in enumerate(location["id"].encode("utf-8")))


def risk_assessment(inputs: dict[str, float]) -> dict[str, Any]:
    bounded = {
        "rainfall_intensity_mm_h": min(100.0, max(0.0, float(inputs["rainfall_intensity_mm_h"]))),
        "cumulative_rainfall_mm": min(500.0, max(0.0, float(inputs["cumulative_rainfall_mm"]))),
        "forecast_rainfall_mm": min(500.0, max(0.0, float(inputs["forecast_rainfall_mm"]))),
        "drainage_capacity": min(1.0, max(0.0, float(inputs["drainage_capacity"]))),
        "drainage_blockage": min(1.0, max(0.0, float(inputs["drainage_blockage"]))),
        "soil_saturation": min(1.0, max(0.0, float(inputs["soil_saturation"]))),
        "river_water_level": min(1.0, max(0.0, float(inputs["river_water_level"]))),
        "elevation_vulnerability": min(1.0, max(0.0, float(inputs["elevation_vulnerability"]))),
        "surface_runoff": min(1.0, max(0.0, float(inputs["surface_runoff"]))),
        "population_exposure": min(1.0, max(0.0, float(inputs["population_exposure"]))),
        "infrastructure_vulnerability": min(1.0, max(0.0, float(inputs["infrastructure_vulnerability"]))),
    }
    norm = lambda value, scale: min(1.0, value / scale)
    rain = (norm(bounded["rainfall_intensity_mm_h"], 50) * 0.34
            + norm(bounded["cumulative_rainfall_mm"], 150) * 0.33
            + norm(bounded["forecast_rainfall_mm"], 120) * 0.33)
    drainage_stress = 1 - bounded["drainage_capacity"] * (1 - bounded["drainage_blockage"])
    hazard = 100 * (rain * 0.46 + drainage_stress * 0.18 + bounded["soil_saturation"] * 0.12
                    + bounded["river_water_level"] * 0.14 + bounded["surface_runoff"] * 0.10)
    waterlogging = 100 * (rain * 0.40 + drainage_stress * 0.35 + bounded["soil_saturation"] * 0.15
                          + bounded["surface_runoff"] * 0.10)
    exposure = 100 * bounded["population_exposure"]
    vulnerability = 100 * (bounded["infrastructure_vulnerability"] * 0.55
                           + bounded["elevation_vulnerability"] * 0.45)
    combined = round(hazard * 0.55 + exposure * 0.25 + vulnerability * 0.20)
    category = "Critical" if combined >= 75 else "High" if combined >= 50 else "Moderate" if combined >= 25 else "Low"
    factors = sorted(
        (("Rainfall loading", rain * 100), ("Drainage stress", drainage_stress * 100),
         ("Soil saturation", bounded["soil_saturation"] * 100), ("River level", bounded["river_water_level"] * 100),
         ("Population exposure", exposure), ("Infrastructure vulnerability", vulnerability)),
        key=lambda item: item[1], reverse=True,
    )
    actions = {
        "Low": ["Keep monitoring local advisories; this synthetic estimate does not confirm safety."],
        "Moderate": ["Avoid standing water and check local advisories before travel.", "Prepare essential items."],
        "High": ["Avoid low-lying routes and do not enter floodwater.", "Keep essential medicines and documents ready."],
        "Critical": ["Move away from floodwater and follow local authority instructions.", "Contact 112 for immediate danger."],
    }[category]
    return {
        "environmental_hazard_score": round(hazard),
        "waterlogging_risk_score": round(waterlogging),
        "flood_risk_score": round(hazard),
        "exposure_score": round(exposure),
        "vulnerability_score": round(vulnerability),
        "combined_risk_score": combined,
        "risk_category": category,
        "contributing_factors": [{"factor": name, "score": round(value)} for name, value in factors],
        "uncertainty": "High; deterministic educational scoring over synthetic inputs, not a validated forecast.",
        "recommended_actions": actions,
        "scoring_note": "Demonstration weights and category boundaries only; not scientifically validated or an official warning.",
    }


def build_environment(*, location_id: str | None = None, name: str | None = None,
                      latitude: float | None = None, longitude: float | None = None,
                      scenario: str = "moderate-rainfall", timestamp: datetime | None = None) -> dict[str, Any]:
    key = scenario.casefold().strip()
    if key not in SCENARIOS:
        raise ValueError(f"Unknown scenario '{scenario}'.")
    location = resolve_location(location_id=location_id, name=name, latitude=latitude, longitude=longitude)
    profile_seed = _seed(location)
    profile_variation = (profile_seed % 100) / 100
    scenario_data = SCENARIOS[key]
    rain = scenario_data["rain"]
    blockage = scenario_data["blockage"]
    river = scenario_data["river"]
    drainage = round(0.38 + (profile_seed % 42) / 100, 2)
    now = (timestamp or datetime.now(timezone.utc)).astimezone(timezone.utc).replace(minute=0, second=0, microsecond=0)
    hourly = []
    for hour in range(24):
        wave = max(0.12, 0.78 + 0.28 * math.sin((hour + profile_seed % 7) * math.pi / 12))
        value = round(rain * wave, 1)
        hourly.append({"timestamp": (now + timedelta(hours=hour)).isoformat(), "precipitation_mm": value})
    daily = [
        {"date": (now.date() + timedelta(days=day)).isoformat(),
         "precipitation_mm": round(max(0.0, rain * (0.50 + ((profile_seed + day * 19) % 70) / 100)), 1)}
        for day in range(7)
    ]
    current_rain = hourly[0]["precipitation_mm"]
    current = {
        "temperature_c": round(23 + profile_variation * 12 - (2 if rain > 20 else 0), 1),
        "humidity_percent": round(52 + profile_variation * 38),
        "wind_speed_kmh": round(5 + (profile_seed % 55) / 10 + rain / 8, 1),
        "precipitation_mm": current_rain,
        "rainfall_intensity": "extreme" if current_rain >= 30 else "heavy" if current_rain >= 15 else "moderate" if current_rain >= 5 else "light" if current_rain > 0 else "none",
    }
    inputs = {
        "rainfall_intensity_mm_h": rain,
        "cumulative_rainfall_mm": round(sum(item["precipitation_mm"] for item in hourly[:6]), 1),
        "forecast_rainfall_mm": round(sum(item["precipitation_mm"] for item in hourly[6:24]), 1),
        "drainage_capacity": drainage,
        "drainage_blockage": blockage,
        "soil_saturation": min(0.95, 0.18 + rain / 80 + profile_variation * 0.22),
        "river_water_level": river,
        "elevation_vulnerability": max(0.05, 0.85 - (profile_seed % 65) / 100),
        "surface_runoff": min(0.95, 0.18 + rain / 70 + blockage * 0.28),
        "population_exposure": 0.35 + (profile_seed % 60) / 100,
        "infrastructure_vulnerability": 0.25 + (profile_seed % 55) / 100,
    }
    assessment = risk_assessment(inputs)
    return {
        "data_type": "synthetic_demonstration_data",
        "demo_data": True,
        "warning": "Hypothetical synthetic information; not real-time, official, or suitable for emergency decisions.",
        "location": location,
        "scenario": {"id": key, "name": scenario_data["label"]},
        "generated_at": now.isoformat(),
        "data_source": {"name": "WEW Kendra seeded local demo dataset", "live_api": False},
        "weather": current,
        "hourly_forecast": hourly,
        "daily_forecast": daily,
        "environment": {
            **inputs,
            "elevation_m": round(4 + profile_variation * 240, 1),
            "waterlogging_depth_cm": round(max(0, assessment["waterlogging_risk_score"] - 30) * 0.32, 1),
            "road_accessibility": round(max(0.05, 1 - assessment["waterlogging_risk_score"] / 125), 2),
            "population_exposure_count": 2500 + profile_seed % 95000,
        },
        "risk_assessment": assessment,
    }


def list_scenarios() -> list[dict[str, str]]:
    return [{"id": key, "name": value["label"], "data_type": "synthetic demonstration scenario"} for key, value in SCENARIOS.items()]
