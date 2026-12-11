import math

from soil_layer import SoilLayer


class SiteModel:

    def __init__(self):

        self.layers = []
        self.water_table_depth = 0.0
        self.water_unit_weight = 9.81

    def add_layer(self, layer):

        if not isinstance(layer, SoilLayer):
            raise TypeError("Expected a SoilLayer object.")

        layer.validate()
        self.layers.append(layer)

    def remove_layer(self, index):

        if index < 0 or index >= len(self.layers):
            raise IndexError("Invalid layer index.")

        self.layers.pop(index)

    def get_layers(self):
        return self.layers.copy()

    def set_water_table_depth(self, depth):

        depth = float(depth)

        if not math.isfinite(depth) or depth < 0:
            raise ValueError(
                "Water table depth must be a finite non-negative number."
            )

        self.water_table_depth = depth

    def get_water_table_depth(self):
        return self.water_table_depth

    def get_total_depth(self):

        return sum(layer.thickness for layer in self.layers)

    def get_layer_boundaries(self):

        boundaries = [0.0]
        depth = 0.0

        for layer in self.layers:
            depth += layer.thickness
            boundaries.append(depth)

        return boundaries

    def validate_depth(self, depth):

        depth = float(depth)

        if not math.isfinite(depth):
            raise ValueError("Depth must be a finite number.")

        if depth < 0 or depth > self.get_total_depth():
            raise ValueError("Depth is outside the soil profile.")

        return depth

    def calculate_total_stress(self, depth):

        depth = self.validate_depth(depth)

        total_stress = 0.0
        top = 0.0

        for layer in self.layers:

            bottom = top + layer.thickness

            if depth <= top:
                break

            actual_bottom = min(bottom, depth)

            total_thickness = actual_bottom - top

            unsaturated_thickness = max(
                0.0,
                min(actual_bottom, self.water_table_depth) - top
            )

            saturated_thickness = (
                total_thickness - unsaturated_thickness
            )

            total_stress += (
                layer.unit_weight * unsaturated_thickness
                + layer.saturated_unit_weight * saturated_thickness
            )

            top = bottom

        return total_stress

    def calculate_pore_pressure(self, depth):

        depth = self.validate_depth(depth)

        return self.water_unit_weight * max(
            0.0, depth - self.water_table_depth
        )

    def calculate_effective_stress(self, depth):

        total_stress = self.calculate_total_stress(depth)
        pore_pressure = self.calculate_pore_pressure(depth)

        return total_stress - pore_pressure

    def calculate_stress_profile(self):

        depths = self.get_layer_boundaries()

        if 0 < self.water_table_depth < self.get_total_depth():
            depths.append(self.water_table_depth)

        depths = sorted(set(depths))

        results = []

        for depth in depths:

            results.append({
                "depth": depth,
                "total_stress": self.calculate_total_stress(depth),
                "pore_pressure": self.calculate_pore_pressure(depth),
                "effective_stress": self.calculate_effective_stress(depth)
            })

        return results

    def get_summary(self):

        total_depth = self.get_total_depth()

        return {
            "number_of_layers": len(self.layers),
            "total_depth": total_depth,
            "water_table_depth": self.water_table_depth,
            "layer_boundaries": self.get_layer_boundaries(),
            "bottom_total_stress":
                self.calculate_total_stress(total_depth),
            "bottom_pore_pressure":
                self.calculate_pore_pressure(total_depth),
            "bottom_effective_stress":
                self.calculate_effective_stress(total_depth)
        }
