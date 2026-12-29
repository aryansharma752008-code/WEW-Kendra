"""Initial WEW Kendra PostgreSQL/PostGIS schema."""

from alembic import op
import geoalchemy2
import sqlalchemy as sa


revision = "0001_initial_database"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.execute("CREATE EXTENSION IF NOT EXISTS postgis")
    op.create_table(
        "users",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("email", sa.String(length=320), nullable=False),
        sa.Column("full_name", sa.String(length=160)),
        sa.Column("preferred_language", sa.String(length=5), server_default="en", nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.UniqueConstraint("email", name="uq_users_email"),
    )
    op.create_table(
        "locations",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("user_id", sa.Integer(), sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False),
        sa.Column("name", sa.String(length=200), nullable=False),
        sa.Column("state", sa.String(length=120)),
        sa.Column("district", sa.String(length=120)),
        sa.Column("timezone", sa.String(length=80)),
        sa.Column("latitude", sa.Numeric(9, 6), nullable=False),
        sa.Column("longitude", sa.Numeric(9, 6), nullable=False),
        sa.Column("geom", geoalchemy2.types.Geography(geometry_type="POINT", srid=4326, spatial_index=False), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.CheckConstraint("latitude >= -90 AND latitude <= 90", name="ck_locations_latitude"),
        sa.CheckConstraint("longitude >= -180 AND longitude <= 180", name="ck_locations_longitude"),
    )
    op.create_index("ix_locations_geom", "locations", ["geom"], unique=False, postgresql_using="gist")
    op.create_table(
        "citizen_reports",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("user_id", sa.Integer(), sa.ForeignKey("users.id", ondelete="RESTRICT"), nullable=False),
        sa.Column("location_id", sa.Integer(), sa.ForeignKey("locations.id", ondelete="SET NULL")),
        sa.Column("category", sa.String(length=80), nullable=False),
        sa.Column("description", sa.Text(), nullable=False),
        sa.Column("status", sa.String(length=30), server_default="submitted", nullable=False),
        sa.Column("latitude", sa.Numeric(9, 6), nullable=False),
        sa.Column("longitude", sa.Numeric(9, 6), nullable=False),
        sa.Column("geom", geoalchemy2.types.Geography(geometry_type="POINT", srid=4326, spatial_index=False), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.CheckConstraint("latitude >= -90 AND latitude <= 90", name="ck_reports_latitude"),
        sa.CheckConstraint("longitude >= -180 AND longitude <= 180", name="ck_reports_longitude"),
        sa.CheckConstraint("status IN ('submitted', 'under_review', 'assigned', 'resolved')", name="ck_reports_status"),
    )
    op.create_index("ix_citizen_reports_geom", "citizen_reports", ["geom"], unique=False, postgresql_using="gist")
    op.create_table(
        "monitoring_stations",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("station_code", sa.String(length=80), nullable=False),
        sa.Column("station_name", sa.String(length=200), nullable=False),
        sa.Column("river_name", sa.String(length=160)),
        sa.Column("state", sa.String(length=120)),
        sa.Column("district", sa.String(length=120)),
        sa.Column("latitude", sa.Numeric(9, 6), nullable=False),
        sa.Column("longitude", sa.Numeric(9, 6), nullable=False),
        sa.Column("source_name", sa.String(length=160)),
        sa.Column("geom", geoalchemy2.types.Geography(geometry_type="POINT", srid=4326, spatial_index=False), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.UniqueConstraint("station_code", name="uq_monitoring_stations_station_code"),
        sa.CheckConstraint("latitude >= -90 AND latitude <= 90", name="ck_stations_latitude"),
        sa.CheckConstraint("longitude >= -180 AND longitude <= 180", name="ck_stations_longitude"),
    )
    op.create_index("ix_monitoring_stations_geom", "monitoring_stations", ["geom"], unique=False, postgresql_using="gist")


def downgrade() -> None:
    op.drop_index("ix_monitoring_stations_geom", table_name="monitoring_stations")
    op.drop_table("monitoring_stations")
    op.drop_index("ix_citizen_reports_geom", table_name="citizen_reports")
    op.drop_table("citizen_reports")
    op.drop_index("ix_locations_geom", table_name="locations")
    op.drop_table("locations")
    op.drop_table("users")
