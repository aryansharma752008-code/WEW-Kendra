"""PostgreSQL/PostGIS ORM models for Phase 9."""

from datetime import datetime

from geoalchemy2 import Geography
from geoalchemy2.elements import WKTElement
from sqlalchemy import CheckConstraint, DateTime, ForeignKey, Index, Integer, Numeric, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.types import TypeDecorator

from app.db.database import Base


class GeographyPoint(TypeDecorator):
    """Use native PostGIS geography in production and WKT text with SQLite."""

    impl = Text
    cache_ok = True
    geometry_type = "POINT"
    srid = 4326

    def load_dialect_impl(self, dialect):
        if dialect.name == "postgresql":
            return dialect.type_descriptor(
                Geography(geometry_type=self.geometry_type, srid=self.srid, spatial_index=False)
            )
        return dialect.type_descriptor(Text())

    def process_bind_param(self, value, dialect):
        return value.desc if isinstance(value, WKTElement) else value


class TimestampMixin:
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)


class User(TimestampMixin, Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    email: Mapped[str] = mapped_column(String(320), unique=True, nullable=False)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    full_name: Mapped[str | None] = mapped_column(String(160))
    phone: Mapped[str | None] = mapped_column(String(30))
    preferred_language: Mapped[str] = mapped_column(String(5), server_default="en", nullable=False)
    account_status: Mapped[str] = mapped_column(String(20), server_default="active", nullable=False)

    __table_args__ = (
        CheckConstraint(
            "account_status IN ('active', 'suspended', 'deactivated')",
            name="ck_users_account_status",
        ),
    )

    locations: Mapped[list["Location"]] = relationship(back_populates="user", cascade="all, delete-orphan")
    reports: Mapped[list["CitizenReport"]] = relationship(back_populates="user")
    sessions: Mapped[list["AuthSession"]] = relationship(back_populates="user", cascade="all, delete-orphan")


class AuthSession(Base):
    __tablename__ = "auth_sessions"
    __table_args__ = (
        Index("ix_auth_sessions_user_id", "user_id"),
        Index("ix_auth_sessions_expires_at", "expires_at"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    token_hash: Mapped[str] = mapped_column(String(64), unique=True, nullable=False)
    expires_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    revoked_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    last_seen_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    user: Mapped[User] = relationship(back_populates="sessions")


class Location(TimestampMixin, Base):
    __tablename__ = "locations"
    __table_args__ = (
        CheckConstraint("latitude >= -90 AND latitude <= 90", name="ck_locations_latitude"),
        CheckConstraint("longitude >= -180 AND longitude <= 180", name="ck_locations_longitude"),
        Index("ix_locations_geom", "geom", postgresql_using="gist"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    state: Mapped[str | None] = mapped_column(String(120))
    district: Mapped[str | None] = mapped_column(String(120))
    timezone: Mapped[str | None] = mapped_column(String(80))
    latitude: Mapped[float] = mapped_column(Numeric(9, 6), nullable=False)
    longitude: Mapped[float] = mapped_column(Numeric(9, 6), nullable=False)
    geom = mapped_column(GeographyPoint(), nullable=False)

    user: Mapped[User] = relationship(back_populates="locations")
    reports: Mapped[list["CitizenReport"]] = relationship(back_populates="location")


class CitizenReport(TimestampMixin, Base):
    __tablename__ = "citizen_reports"
    __table_args__ = (
        CheckConstraint("latitude >= -90 AND latitude <= 90", name="ck_reports_latitude"),
        CheckConstraint("longitude >= -180 AND longitude <= 180", name="ck_reports_longitude"),
        CheckConstraint("status IN ('submitted', 'under_review', 'verified', 'in_progress', 'resolved', 'rejected')", name="ck_reports_status"),
        CheckConstraint("severity IN ('low', 'moderate', 'high', 'very_high')", name="ck_reports_severity"),
        Index("ix_citizen_reports_geom", "geom", postgresql_using="gist"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="RESTRICT"), nullable=False)
    location_id: Mapped[int | None] = mapped_column(ForeignKey("locations.id", ondelete="SET NULL"))
    category: Mapped[str] = mapped_column(String(80), nullable=False)
    description: Mapped[str] = mapped_column(Text, nullable=False)
    status: Mapped[str] = mapped_column(String(30), server_default="submitted", nullable=False)
    severity: Mapped[str | None] = mapped_column(String(20))
    state: Mapped[str | None] = mapped_column(String(120))
    district: Mapped[str | None] = mapped_column(String(120))
    city: Mapped[str | None] = mapped_column(String(160))
    latitude: Mapped[float] = mapped_column(Numeric(9, 6), nullable=False)
    longitude: Mapped[float] = mapped_column(Numeric(9, 6), nullable=False)
    geom = mapped_column(GeographyPoint(), nullable=False)

    user: Mapped[User] = relationship(back_populates="reports")
    location: Mapped[Location | None] = relationship(back_populates="reports")


class MonitoringStation(TimestampMixin, Base):
    __tablename__ = "monitoring_stations"
    __table_args__ = (
        CheckConstraint("latitude >= -90 AND latitude <= 90", name="ck_stations_latitude"),
        CheckConstraint("longitude >= -180 AND longitude <= 180", name="ck_stations_longitude"),
        Index("ix_monitoring_stations_geom", "geom", postgresql_using="gist"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    station_code: Mapped[str] = mapped_column(String(80), unique=True, nullable=False)
    station_name: Mapped[str] = mapped_column(String(200), nullable=False)
    river_name: Mapped[str | None] = mapped_column(String(160))
    state: Mapped[str | None] = mapped_column(String(120))
    district: Mapped[str | None] = mapped_column(String(120))
    latitude: Mapped[float] = mapped_column(Numeric(9, 6), nullable=False)
    longitude: Mapped[float] = mapped_column(Numeric(9, 6), nullable=False)
    source_name: Mapped[str | None] = mapped_column(String(160))
    geom = mapped_column(GeographyPoint(), nullable=False)
