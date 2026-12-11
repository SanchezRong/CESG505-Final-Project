from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
    QAbstractItemView
)

from PyQt6.QtCore import Qt


class LayerTableWidget(QWidget):

    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):

        main_layout = QVBoxLayout(self)

        self.LB_title = QLabel("Soil Layer Information")

        main_layout.addWidget(self.LB_title)

        self.TW_layers = QTableWidget()

        headers = [
            "ID",
            "Layer Name",
            "Thickness (m)",
            "Natural γ (kN/m³)",
            "Saturated γ (kN/m³)",
            "Top Depth (m)",
            "Bottom Depth (m)"
        ]

        self.TW_layers.setColumnCount(len(headers))

        self.TW_layers.setHorizontalHeaderLabels(
            headers
        )

        self.TW_layers.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )

        self.TW_layers.setSelectionBehavior(
            QAbstractItemView.SelectionBehavior.SelectRows
        )

        self.TW_layers.setSelectionMode(
            QAbstractItemView.SelectionMode.SingleSelection
        )

        self.TW_layers.setEditTriggers(
            QAbstractItemView.EditTrigger.NoEditTriggers
        )

        self.TW_layers.setAlternatingRowColors(True)

        self.TW_layers.verticalHeader().setVisible(False)

        main_layout.addWidget(self.TW_layers)

    def update_table(self, layers):

        self.TW_layers.clearContents()

        self.TW_layers.setRowCount(len(layers))

        top_depth = 0.0

        for row, layer in enumerate(layers):

            bottom_depth = top_depth + layer.thickness

            values = [
                str(row + 1),
                layer.name,
                f"{layer.thickness:.2f}",
                f"{layer.unit_weight:.2f}",
                f"{layer.saturated_unit_weight:.2f}",
                f"{top_depth:.2f}",
                f"{bottom_depth:.2f}"
            ]

            for column, value in enumerate(values):

                item = QTableWidgetItem(value)

                item.setTextAlignment(
                    Qt.AlignmentFlag.AlignCenter
                )

                self.TW_layers.setItem(
                    row, column, item
                )

            top_depth = bottom_depth

        self.TW_layers.clearSelection()

    def get_selected_index(self):

        rows = self.TW_layers.selectionModel().selectedRows()

        if not rows:
            return -1

        return rows[0].row()
