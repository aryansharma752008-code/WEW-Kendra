import unittest

from app.services.demo_environment import build_environment, locations, risk_assessment, search_locations


class DemoEnvironmentTests(unittest.TestCase):
    def test_catalog_includes_required_cities_and_is_searchable_offline(self):
        names = {item["name"] for item in locations()}
        self.assertTrue({"Delhi", "Mumbai", "Chennai", "Kolkata", "Bengaluru", "Agra"} <= names)
        self.assertEqual(search_locations("agra")[0]["id"], "agra")
        self.assertEqual(search_locations("Uttar Pradesh")[0]["state"], "Uttar Pradesh")

    def test_same_location_and_scenario_are_reproducible(self):
        first = build_environment(location_id="guwahati", scenario="heavy-rainfall")
        second = build_environment(location_id="guwahati", scenario="heavy-rainfall")
        self.assertEqual(first["environment"], second["environment"])
        self.assertEqual(first["risk_assessment"], second["risk_assessment"])
        self.assertTrue(first["demo_data"])
        self.assertFalse(first["data_source"]["live_api"])

    def test_scenario_changes_rainfall_and_risk_inputs(self):
        normal = build_environment(location_id="patna", scenario="normal")
        extreme = build_environment(location_id="patna", scenario="extreme-rainfall")
        self.assertGreater(extreme["weather"]["precipitation_mm"], normal["weather"]["precipitation_mm"])
        self.assertGreater(
            extreme["risk_assessment"]["combined_risk_score"],
            normal["risk_assessment"]["combined_risk_score"],
        )

    def test_unknown_scenario_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "Unknown scenario"):
            build_environment(location_id="delhi", scenario="not-a-scenario")

    def test_risk_scores_are_bounded_and_explainable(self):
        result = risk_assessment({
            "rainfall_intensity_mm_h": 1000,
            "cumulative_rainfall_mm": 500,
            "forecast_rainfall_mm": 500,
            "drainage_capacity": 0.1,
            "drainage_blockage": 1,
            "soil_saturation": 1,
            "river_water_level": 1,
            "elevation_vulnerability": 1,
            "surface_runoff": 1,
            "population_exposure": 1,
            "infrastructure_vulnerability": 1,
        })
        self.assertEqual(result["combined_risk_score"], 100)
        self.assertEqual(result["risk_category"], "Critical")
        self.assertTrue(result["contributing_factors"])
        self.assertIn("not scientifically validated", result["scoring_note"])


if __name__ == "__main__":
    unittest.main()
