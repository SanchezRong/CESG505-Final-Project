from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QFormLayout,
    QGroupBox,
    QLineEdit,
    QDoubleSpinBox,
    QPushButton,
    QMessageBox
)

from PyQt6.QtCore import pyqtSignal

from soil_layer import SoilLayer


class LayerInputWidget(QWidget):

    layer_added = pyqtSignal(object)
    remove_requested = pyqtSignal()
    water_table_changed = pyqtSignal(float)

    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):

        main_layout = QVBoxLayout(self)

        # Soil layer properties

        self.GB_layer = QGroupBox("Layer Properties")
        form_layout = QFormLayout(self.GB_layer)

        self.LE_name = QLineEdit()
        self.LE_name.setPlaceholderText("e.g. Sand")

        self.DSB_thickness = QDoubleSpinBox()
        self.DSB_thickness.setRange(0.01, 10000)
        self.DSB_thickness.setDecimals(2)
        self.DSB_thickness.setValue(3.0)
        self.DSB_thickness.setSuffix(" m")

        self.DSB_unit_weight = QDoubleSpinBox()
        self.DSB_unit_weight.setRange(0.01, 100)
        self.DSB_unit_weight.setDecimals(2)
        self.DSB_unit_weight.setValue(18.0)
        self.DSB_unit_weight.setSuffix(" kN/m³")

        self.DSB_saturated_unit_weight = QDoubleSpinBox()
        self.DSB_saturated_unit_weight.setRange(0.01, 100)
        self.DSB_saturated_unit_weight.setDecimals(2)
        self.DSB_saturated_unit_weight.setValue(20.0)
        self.DSB_saturated_unit_weight.setSuffix(" kN/m³")

        form_layout.addRow("Layer Name:", self.LE_name)

        form_layout.addRow(
            "Thickness:", self.DSB_thickness
        )

        form_layout.addRow(
            "Natural Unit Weight:",
            self.DSB_unit_weight
        )

        form_layout.addRow(
            "Saturated Unit Weight:",
            self.DSB_saturated_unit_weight
        )

        self.PB_add = QPushButton("Add Layer")
        self.PB_remove = QPushButton("Remove Selected Layer")

        form_layout.addRow(self.PB_add)
        form_layout.addRow(self.PB_remove)

        main_layout.addWidget(self.GB_layer)

        # Groundwater properties

        self.GB_water = QGroupBox("Groundwater")
        water_layout = QFormLayout(self.GB_water)

        self.DSB_water_table = QDoubleSpinBox()
        self.DSB_water_table.setRange(0, 1000000)
        self.DSB_water_table.setDecimals(2)
        self.DSB_water_table.setValue(0.0)
        self.DSB_water_table.setSingleStep(0.5)
        self.DSB_water_table.setSuffix(" m")

        water_layout.addRow(
            "Water Table Depth:",
            self.DSB_water_table
        )

        main_layout.addWidget(self.GB_water)

        main_layout.addStretch()

        # Connect signals

        self.PB_add.clicked.connect(
            self.emit_layer_data
        )

        self.PB_remove.clicked.connect(
            lambda: self.remove_requested.emit()
        )

        self.DSB_water_table.valueChanged.connect(
            self.water_table_changed.emit
        )

    def get_layer_data(self):

        return SoilLayer(
            self.LE_name.text(),
            self.DSB_thickness.value(),
            self.DSB_unit_weight.value(),
            self.DSB_saturated_unit_weight.value()
        )

    def clear_inputs(self):

        self.LE_name.clear()
        self.LE_name.setFocus()

    def emit_layer_data(self):

        try:
            layer = self.get_layer_data()

        except ValueError as error:

            QMessageBox.warning(
                self,
                "Invalid Input",
                str(error)
            )

            return

        self.layer_added.emit(layer)

        self.clear_inputs()
