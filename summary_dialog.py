from PyQt6.QtWidgets import (
    QDialog,
    QVBoxLayout,
    QLabel,
    QPushButton,
    QScrollArea
)

from PyQt6.QtCore import Qt


class SummaryDialog(QDialog):

    def __init__(self, model):
        super().__init__()

        self.model = model

        self.initUI()
        self.update_summary()

    def initUI(self):

        self.setWindowTitle("Model Summary")
        self.resize(450, 420)

        main_layout = QVBoxLayout(self)

        self.LB_summary = QLabel()
        self.LB_summary.setWordWrap(True)

        self.LB_summary.setTextFormat(
            Qt.TextFormat.PlainText
        )

        self.LB_summary.setAlignment(
            Qt.AlignmentFlag.AlignTop
        )

        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setWidget(self.LB_summary)

        main_layout.addWidget(self.scroll_area)

        self.PB_close = QPushButton("Close")

        self.PB_close.clicked.connect(self.accept)

        main_layout.addWidget(self.PB_close)

    def update_summary(self):

        summary = self.model.get_summary()

        lines = [
            "SITE MODEL SUMMARY",
            "",
            f"Number of Layers: {summary['number_of_layers']}",
            f"Total Depth: {summary['total_depth']:.2f} m",
            f"Water Table Depth: {summary['water_table_depth']:.2f} m",
            "",
            "STRESS AT BOTTOM OF PROFILE",
            "",
            f"Total Stress: {summary['bottom_total_stress']:.2f} kPa",
            f"Pore Water Pressure: {summary['bottom_pore_pressure']:.2f} kPa",
            f"Effective Stress: {summary['bottom_effective_stress']:.2f} kPa",
            "",
            "SOIL LAYERS",
            ""
        ]

        top_depth = 0.0

        for index, layer in enumerate(
            self.model.get_layers()
        ):

            bottom_depth = top_depth + layer.thickness

            lines.append(
                f"{index + 1}. {layer.name}: "
                f"{top_depth:.2f} - {bottom_depth:.2f} m"
            )

            top_depth = bottom_depth

        self.LB_summary.setText("\n".join(lines))
