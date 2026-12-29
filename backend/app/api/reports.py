"""Authenticated citizen reports and anonymous PostGIS aggregates."""

from datetime import datetime
import math
from typing import Literal

from fastapi import APIRouter, Depends, HTTPException, Query
from geoalchemy2.elements import WKTElement
from pydantic import BaseModel, ConfigDict, Field, field_validator
from sqlalchemy import select, text
from sqlalchemy.orm import Session

from app.api.auth import get_current_user
from app.db.database import get_db
from app.db.models import CitizenReport, Location, User


router = APIRouter(prefix="/api/reports", tags=["reports"])
Category = Literal["urban_waterlogging", "flooding", "blocked_drainage", "road_blockage_due_to_water", "damaged_drainage_infrastructure", "other"]
Severity = Literal["low", "moderate", "high", "very_high"]


class ReportInput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    category: Category
    description: str = Field(min_length=10, max_length=2000)
    state: str = Field(min_length=1, max_length=120)
    district: str = Field(min_length=1, max_length=120)
    city: str = Field(min_length=1, max_length=160)
    latitude: float = Field(ge=-90, le=90, allow_inf_nan=False)
    longitude: float = Field(ge=-180, le=180, allow_inf_nan=False)
    severity: Severity
    location_id: int | None = None

    @field_validator("description", "state", "district", "city")
    @classmethod
    def trim_nonempty(cls, value: str) -> str:
        value = " ".join(value.split())
        if not value:
            raise ValueError("Field cannot be blank")
        return value


class ReportOutput(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    category: str
    description: str
    state: str | None
    district: str | None
    city: str | None
    latitude: float
    longitude: float
    severity: str | None
    status: str
    created_at: datetime
    updated_at: datetime


def _owned(report_id: int, user: User, db: Session) -> CitizenReport:
    report = db.scalar(select(CitizenReport).where(CitizenReport.id == report_id, CitizenReport.user_id == user.id))
    if report is None:
        raise HTTPException(status_code=404, detail="Report not found.")
    return report


@router.post("", response_model=ReportOutput, status_code=201)
def submit_report(payload: ReportInput, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    if payload.location_id is not None:
        location = db.scalar(select(Location).where(Location.id == payload.location_id, Location.user_id == user.id))
        if location is None:
            raise HTTPException(status_code=422, detail="Location is not available for this account.")
    report = CitizenReport(
        user_id=user.id,
        location_id=payload.location_id,
        category=payload.category,
        description=payload.description,
        state=payload.state,
        district=payload.district,
        city=payload.city,
        latitude=payload.latitude,
        longitude=payload.longitude,
        severity=payload.severity,
        status="submitted",
        geom=WKTElement(f"POINT({payload.longitude} {payload.latitude})", srid=4326),
    )
    db.add(report)
    db.commit()
    db.refresh(report)
    return report


@router.get("", response_model=list[ReportOutput])
def my_reports(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return db.scalars(select(CitizenReport).where(CitizenReport.user_id == user.id).order_by(CitizenReport.created_at.desc())).all()


@router.get("/public/nearby")
def nearby_reports(
    latitude: float = Query(ge=-90, le=90, allow_inf_nan=False),
    longitude: float = Query(ge=-180, le=180, allow_inf_nan=False),
    radius_km: int = Query(5),
    category: Category | None = None,
    db: Session = Depends(get_db),
):
    if radius_km not in (1, 5, 10):
        raise HTTPException(status_code=422, detail="Radius must be 1, 5, or 10 km.")
    if db.get_bind().dialect.name == "sqlite":
        latitude_delta = radius_km / 110.574
        longitude_delta = radius_km / max(1.0, 111.320 * abs(math.cos(math.radians(latitude))))
        filters = [
            CitizenReport.latitude.between(latitude - latitude_delta, latitude + latitude_delta),
            CitizenReport.longitude.between(longitude - longitude_delta, longitude + longitude_delta),
        ]
        if category:
            filters.append(CitizenReport.category == category)
        candidates = db.scalars(select(CitizenReport).where(*filters)).all()
        groups: dict[tuple[float, float, str], int] = {}
        for report in candidates:
            lat, lon = float(report.latitude), float(report.longitude)
            delta_lat = math.radians(lat - latitude)
            delta_lon = math.radians(lon - longitude)
            haversine = (
                math.sin(delta_lat / 2) ** 2
                + math.cos(math.radians(latitude))
                * math.cos(math.radians(lat))
                * math.sin(delta_lon / 2) ** 2
            )
            distance_km = 6371.0088 * 2 * math.asin(min(1.0, math.sqrt(haversine)))
            if distance_km > radius_km:
                continue
            cell_lat = round(lat / 0.05) * 0.05
            cell_lon = round(lon / 0.05) * 0.05
            key = (round(cell_lat, 2), round(cell_lon, 2), report.category)
            groups[key] = groups.get(key, 0) + 1
        return {
            "data_type": "unverified_citizen_reports",
            "radius_km": radius_km,
            "privacy": "Markers are grouped into approximate 0.05-degree cells; private descriptions and identities are withheld.",
            "groups": [
                {"latitude": lat, "longitude": lon, "category": report_category, "report_count": count}
                for (lat, lon, report_category), count in sorted(groups.items(), key=lambda item: item[1], reverse=True)
            ],
        }
    # Query precise geography but release only 0.05-degree grid cells (~5 km).
    rows = db.execute(text("""
        SELECT ST_Y(ST_SnapToGrid(geom::geometry, 0.05)) AS latitude,
               ST_X(ST_SnapToGrid(geom::geometry, 0.05)) AS longitude,
               category, count(*) AS report_count
        FROM citizen_reports
        WHERE ST_DWithin(geom, ST_SetSRID(ST_MakePoint(:lon, :lat), 4326)::geography, :meters)
          AND (CAST(:category AS text) IS NULL OR category = CAST(:category AS text))
        GROUP BY 1, 2, 3 ORDER BY report_count DESC
    """), {"lat": latitude, "lon": longitude, "meters": radius_km * 1000, "category": category}).mappings().all()
    return {"data_type": "unverified_citizen_reports", "radius_km": radius_km,
            "privacy": "Markers are grouped into approximate 0.05-degree cells; private descriptions and identities are withheld.",
            "groups": [dict(row) for row in rows]}


@router.get("/public/concentration")
def report_concentration(latitude: float = Query(ge=-90, le=90, allow_inf_nan=False), longitude: float = Query(ge=-180, le=180, allow_inf_nan=False), db: Session = Depends(get_db)):
    results = {radius: nearby_reports(latitude, longitude, radius, None, db)["groups"] for radius in (1, 5, 10)}
    return {"data_type": "unverified_citizen_reports", "counts_by_radius_km": {radius: sum(group["report_count"] for group in groups) for radius, groups in results.items()}, "groups_by_radius_km": results}


@router.get("/{report_id}", response_model=ReportOutput)
def get_report(report_id: int, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return _owned(report_id, user, db)


@router.get("/{report_id}/status")
def report_status(report_id: int, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    report = _owned(report_id, user, db)
    return {"id": report.id, "status": report.status, "updated_at": report.updated_at}
