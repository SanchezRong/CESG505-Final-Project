import unittest

from soil_layer import SoilLayer
from site_model import SiteModel


class TestSiteModel(unittest.TestCase):

    def setUp(self):

        self.model = SiteModel()

        self.model.add_layer(
            SoilLayer("Sand", 3, 18, 20)
        )

        self.model.add_layer(
            SoilLayer("Clay", 4, 17, 19)
        )

        self.model.add_layer(
            SoilLayer("Gravel", 3, 19, 21)
        )

        self.model.set_water_table_depth(2.0)

    def test_total_depth(self):

        self.assertAlmostEqual(
            self.model.get_total_depth(), 10.0
        )

    def test_layer_boundaries(self):

        self.assertEqual(
            self.model.get_layer_boundaries(),
            [0.0, 3.0, 7.0, 10.0]
        )

    def test_total_stress(self):

        self.assertAlmostEqual(
            self.model.calculate_total_stress(10), 195.0
        )

    def test_pore_pressure(self):

        self.assertAlmostEqual(
            self.model.calculate_pore_pressure(10), 78.48
        )

    def test_effective_stress(self):

        self.assertAlmostEqual(
            self.model.calculate_effective_stress(10), 116.52
        )

    def test_water_table_below_profile(self):

        self.model.set_water_table_depth(20)

        self.assertAlmostEqual(
            self.model.calculate_total_stress(10), 179.0
        )

        self.assertAlmostEqual(
            self.model.calculate_effective_stress(10), 179.0
        )

    def test_fully_saturated_profile(self):

        self.model.set_water_table_depth(0)

        self.assertAlmostEqual(
            self.model.calculate_total_stress(10), 199.0
        )

        self.assertAlmostEqual(
            self.model.calculate_effective_stress(10), 100.9
        )

    def test_water_table_at_layer_boundary(self):

        self.model.set_water_table_depth(3)

        self.assertAlmostEqual(
            self.model.calculate_total_stress(10), 193.0
        )

        self.assertAlmostEqual(
            self.model.calculate_effective_stress(10), 124.33
        )

    def test_stress_profile(self):

        results = self.model.calculate_stress_profile()

        depths = [row["depth"] for row in results]

        self.assertEqual(
            depths, [0.0, 2.0, 3.0, 7.0, 10.0]
        )

        self.assertAlmostEqual(
            results[-1]["effective_stress"], 116.52
        )

    def test_remove_layer(self):

        self.model.remove_layer(1)

        self.assertEqual(
            len(self.model.get_layers()), 2
        )

        self.assertAlmostEqual(
            self.model.get_total_depth(), 6.0
        )

    def test_empty_model(self):

        model = SiteModel()

        self.assertEqual(model.get_total_depth(), 0)

        self.assertEqual(
            model.calculate_total_stress(0), 0
        )

        self.assertEqual(
            model.calculate_effective_stress(0), 0
        )

    def test_invalid_depth(self):

        with self.assertRaises(ValueError):
            self.model.calculate_total_stress(-1)

        with self.assertRaises(ValueError):
            self.model.calculate_total_stress(11)

    def test_invalid_water_table(self):

        with self.assertRaises(ValueError):
            self.model.set_water_table_depth(-2)

    def test_invalid_layer(self):

        with self.assertRaises(ValueError):
            SoilLayer("Invalid", -3, 18, 20)


if __name__ == "__main__":
    unittest.main()
