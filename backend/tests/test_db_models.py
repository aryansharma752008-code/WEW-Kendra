import unittest

from app.db.database import Base
from app.db.models import CitizenReport, Location, MonitoringStation, User


class DatabaseModelTests(unittest.TestCase):
    def test_expected_tables_and_spatial_indexes_exist(self):
        self.assertEqual(
            set(Base.metadata.tables),
            {"users", "locations", "citizen_reports", "monitoring_stations", "auth_sessions"},
        )
        indexes = {
            index.name
            for table in Base.metadata.tables.values()
            for index in table.indexes
        }
        self.assertEqual(
            indexes,
            {
                "ix_locations_geom",
                "ix_citizen_reports_geom",
                "ix_monitoring_stations_geom",
                "ix_auth_sessions_user_id",
                "ix_auth_sessions_expires_at",
            },
        )

    def test_relationships_are_declared(self):
        self.assertIn("locations", User.__mapper__.relationships)
        self.assertIn("reports", User.__mapper__.relationships)
        self.assertIn("user", Location.__mapper__.relationships)
        self.assertIn("location", CitizenReport.__mapper__.relationships)
        self.assertEqual(MonitoringStation.__tablename__, "monitoring_stations")

    def test_geography_columns_use_wgs84(self):
        for model in (Location, CitizenReport, MonitoringStation):
            self.assertEqual(model.__table__.c.geom.type.srid, 4326)
            self.assertEqual(model.__table__.c.geom.type.geometry_type, "POINT")


if __name__ == "__main__":
    unittest.main()
