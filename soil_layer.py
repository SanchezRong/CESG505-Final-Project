import math


class SoilLayer:

    def __init__(self, name, thickness, unit_weight,
                 saturated_unit_weight):

        self.name = name.strip()
        self.thickness = float(thickness)
        self.unit_weight = float(unit_weight)
        self.saturated_unit_weight = float(saturated_unit_weight)

        self.validate()

    def get_name(self):
        return self.name

    def get_thickness(self):
        return self.thickness

    def get_unit_weight(self):
        return self.unit_weight

    def get_saturated_unit_weight(self):
        return self.saturated_unit_weight

    def validate(self):

        if not self.name:
            raise ValueError("Layer name cannot be empty.")

        values = [
            self.thickness,
            self.unit_weight,
            self.saturated_unit_weight
        ]

        if not all(math.isfinite(value) for value in values):
            raise ValueError("Layer properties must be finite numbers.")

        if self.thickness <= 0:
            raise ValueError("Layer thickness must be positive.")

        if self.unit_weight <= 0:
            raise ValueError("Unit weight must be positive.")

        if self.saturated_unit_weight < self.unit_weight:
            raise ValueError(
                "Saturated unit weight cannot be less than unit weight."
            )

        if self.saturated_unit_weight <= 9.81:
            raise ValueError(
                "Saturated unit weight must be greater than water unit weight."
            )

        return True
