from pathlib import Path

import pandas as pd

from PyQt6.QtWidgets import (
    QMainWindow,
    QWidget,
    QHBoxLayout,
    QVBoxLayout,
    QFileDialog,
    QMessageBox
)

from PyQt6.QtGui import QAction

from site_model import SiteModel
from layer_input_widget import LayerInputWidget
from layer_table_widget import LayerTableWidget
from stress_plot_widget import StressPlotWidget
from summary_dialog import SummaryDialog


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.model = SiteModel()

        self.initUI()
        self.create_menus()
        self.connect_signals()
        self.update_views()

    def initUI(self):

        self.setWindowTitle(
            "Site Model - Vertical Stress Analysis"
        )

        self.resize(1400, 850)
        self.setMinimumSize(1000, 650)

        self.central_widget = QWidget()

        self.setCentralWidget(self.central_widget)

        main_layout = QHBoxLayout(
            self.central_widget
        )

        # Create GUI components

        self.input_widget = LayerInputWidget()
        self.table_widget = LayerTableWidget()
        self.plot_widget = StressPlotWidget()

        self.input_widget.setMinimumWidth(280)
        self.input_widget.setMaximumWidth(350)

        # Right panel

        right_layout = QVBoxLayout()

        right_layout.addWidget(
            self.table_widget, 1
        )

        right_layout.addWidget(
            self.plot_widget, 3
        )

        main_layout.addWidget(
            self.input_widget
        )

        main_layout.addLayout(
            right_layout, 1
        )

        self.status_bar = self.statusBar()

    def create_menus(self):

        self.menu_bar = self.menuBar()

        # File menu

        self.menu_file = self.menu_bar.addMenu(
            "&File"
        )

        self.action_export_png = QAction(
            "Export PNG", self
        )

        self.action_export_pdf = QAction(
            "Export PDF", self
        )

        self.action_export_excel = QAction(
            "Export Excel", self
        )

        self.action_exit = QAction(
            "Exit", self
        )

        self.menu_file.addAction(
            self.action_export_png
        )

        self.menu_file.addAction(
            self.action_export_pdf
        )

        self.menu_file.addAction(
            self.action_export_excel
        )

        self.menu_file.addSeparator()

        self.menu_file.addAction(
            self.action_exit
        )

        # View menu

        self.menu_view = self.menu_bar.addMenu(
            "&View"
        )

        self.action_summary = QAction(
            "Model Summary", self
        )

        self.menu_view.addAction(
            self.action_summary
        )

        # Help menu

        self.menu_help = self.menu_bar.addMenu(
            "&Help"
        )

        self.action_about = QAction(
            "About the App", self
        )

        self.menu_help.addAction(
            self.action_about
        )

    def connect_signals(self):

        # Connect input widget signals

        self.input_widget.layer_added.connect(
            self.add_layer
        )

        self.input_widget.remove_requested.connect(
            self.remove_layer
        )

        self.input_widget.water_table_changed.connect(
            self.update_water_table
        )

        # Connect menu actions

        self.action_export_png.triggered.connect(
            self.export_png
        )

        self.action_export_pdf.triggered.connect(
            self.export_pdf
        )

        self.action_export_excel.triggered.connect(
            self.export_excel
        )

        self.action_summary.triggered.connect(
            self.show_summary
        )

        self.action_about.triggered.connect(
            self.show_about
        )

        self.action_exit.triggered.connect(
            self.close
        )

    def add_layer(self, layer):

        self.model.add_layer(layer)

        self.update_views()

        self.status_bar.showMessage(
            f"Layer added: {layer.name}", 3000
        )

    def remove_layer(self):

        index = self.table_widget.get_selected_index()

        if index == -1:

            QMessageBox.warning(
                self,
                "No Layer Selected",
                "Please select a soil layer to remove."
            )

            return

        layer = self.model.get_layers()[index]

        self.model.remove_layer(index)

        self.update_views()

        self.status_bar.showMessage(
            f"Layer removed: {layer.name}", 3000
        )

    def update_water_table(self, depth):

        self.model.set_water_table_depth(depth)

        self.update_views()

        self.status_bar.showMessage(
            f"Water table updated: {depth:.2f} m",
            3000
        )

    def update_views(self):

        self.table_widget.update_table(
            self.model.get_layers()
        )

        self.plot_widget.update_plot(
            self.model
        )

        self.status_bar.showMessage(
            f"Layers: {len(self.model.get_layers())} | "
            f"Total Depth: {self.model.get_total_depth():.2f} m"
        )

    def export_png(self):

        self.export_plot(
            "PNG",
            "soil_profile.png",
            "PNG Files (*.png)",
            ".png"
        )

    def export_pdf(self):

        self.export_plot(
            "PDF",
            "soil_profile.pdf",
            "PDF Files (*.pdf)",
            ".pdf"
        )

    def export_plot(self, file_type, default_name,
                    file_filter, extension):

        filename, _ = QFileDialog.getSaveFileName(
            self,
            f"Export {file_type}",
            default_name,
            file_filter
        )

        if not filename:
            return

        if Path(filename).suffix.lower() != extension:
            filename += extension

        try:

            self.plot_widget.export_figure(
                filename
            )

            self.status_bar.showMessage(
                f"{file_type} exported successfully.",
                5000
            )

        except Exception as error:

            QMessageBox.warning(
                self,
                "Export Error",
                str(error)
            )

    def export_excel(self):

        filename, _ = QFileDialog.getSaveFileName(
            self,
            "Export Excel",
            "soil_model_results.xlsx",
            "Excel Files (*.xlsx)"
        )

        if not filename:
            return

        if not filename.lower().endswith(".xlsx"):
            filename += ".xlsx"

        layer_rows = []

        top_depth = 0.0

        for index, layer in enumerate(
            self.model.get_layers()
        ):

            bottom_depth = top_depth + layer.thickness

            layer_rows.append([
                index + 1,
                layer.name,
                layer.thickness,
                layer.unit_weight,
                layer.saturated_unit_weight,
                top_depth,
                bottom_depth
            ])

            top_depth = bottom_depth

        layer_data = pd.DataFrame(
            layer_rows,
            columns=[
                "Layer ID",
                "Layer Name",
                "Thickness (m)",
                "Natural Unit Weight (kN/m³)",
                "Saturated Unit Weight (kN/m³)",
                "Top Depth (m)",
                "Bottom Depth (m)"
            ]
        )

        stress_data = pd.DataFrame(
            self.model.calculate_stress_profile()
        )

        stress_data = stress_data.rename(
            columns={
                "depth": "Depth (m)",
                "total_stress": "Total Stress (kPa)",
                "pore_pressure": "Pore Pressure (kPa)",
                "effective_stress": "Effective Stress (kPa)"
            }
        )

        summary = self.model.get_summary()

        summary_data = pd.DataFrame({
            "Property": [
                "Number of Layers",
                "Total Depth (m)",
                "Water Table Depth (m)",
                "Bottom Total Stress (kPa)",
                "Bottom Pore Pressure (kPa)",
                "Bottom Effective Stress (kPa)"
            ],
            "Value": [
                summary["number_of_layers"],
                summary["total_depth"],
                summary["water_table_depth"],
                summary["bottom_total_stress"],
                summary["bottom_pore_pressure"],
                summary["bottom_effective_stress"]
            ]
        })

        try:

            with pd.ExcelWriter(
                filename,
                engine="openpyxl"
            ) as writer:

                layer_data.to_excel(
                    writer,
                    sheet_name="Soil Layers",
                    index=False
                )

                stress_data.to_excel(
                    writer,
                    sheet_name="Stress Results",
                    index=False
                )

                summary_data.to_excel(
                    writer,
                    sheet_name="Summary",
                    index=False
                )

            self.status_bar.showMessage(
                "Excel file exported successfully.",
                5000
            )

        except Exception as error:

            QMessageBox.warning(
                self,
                "Export Error",
                str(error)
            )

    def show_summary(self):

        dialog = SummaryDialog(self.model)

        dialog.setParent(self, dialog.windowFlags())

        dialog.exec()

    def show_about(self):

        QMessageBox.about(
            self,
            "About the App",
            "Site Model Application\n\n"
            "Version 1.0\n\n"
            "CESG 505 - Final Exam Project\n"
            "University of Washington\n"
            "Autumn 2026\n\n"
            "A Python application for modeling soil "
            "layers and calculating vertical stresses.\n\n"
            "Developed using PyQt6, Matplotlib, "
            "Pandas, and OpenPyXL."
        )
