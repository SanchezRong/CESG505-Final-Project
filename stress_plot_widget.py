from PyQt6.QtWidgets import QWidget, QVBoxLayout

from matplotlib.figure import Figure

from matplotlib.backends.backend_qtagg import (
    FigureCanvasQTAgg,
    NavigationToolbar2QT
)

from matplotlib.patches import Rectangle


class StressPlotWidget(QWidget):

    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):

        main_layout = QVBoxLayout(self)

        self.figure = Figure(
            figsize=(8, 5),
            layout="constrained"
        )

        self.canvas = FigureCanvasQTAgg(
            self.figure
        )

        self.toolbar = NavigationToolbar2QT(
            self.canvas, self
        )

        self.ax_profile, self.ax_stress = (
            self.figure.subplots(
                1, 2,
                sharey=True,
                gridspec_kw={
                    "width_ratios": [1, 2]
                }
            )
        )

        main_layout.addWidget(self.toolbar)
        main_layout.addWidget(self.canvas)

    def update_plot(self, model):

        self.ax_profile.clear()
        self.ax_stress.clear()

        total_depth = model.get_total_depth()

        if total_depth == 0:

            self.ax_profile.set_title("Soil Profile")
            self.ax_stress.set_title("Vertical Stress")

            self.ax_profile.text(
                0.5, 0.5,
                "No soil layers",
                ha="center",
                va="center",
                transform=self.ax_profile.transAxes
            )

            self.ax_stress.text(
                0.5, 0.5,
                "Add layers to calculate stresses",
                ha="center",
                va="center",
                transform=self.ax_stress.transAxes
            )

            self.ax_profile.set_ylim(1, 0)
            self.ax_profile.set_xticks([])
            self.ax_stress.set_xlabel("Stress (kPa)")

        else:

            self.plot_soil_profile(model)
            self.plot_stresses(model)

            self.ax_profile.set_ylim(
                total_depth, 0
            )

        self.canvas.draw()

    def plot_soil_profile(self, model):

        colors = [
            "#D9BF91",
            "#B99179",
            "#A8B7AE",
            "#8CA6BE",
            "#C5B3D0",
            "#C8C89B"
        ]

        top_depth = 0.0

        for index, layer in enumerate(
            model.get_layers()
        ):

            color = colors[index % len(colors)]

            rectangle = Rectangle(
                (0.2, top_depth),
                0.6,
                layer.thickness,
                facecolor=color,
                edgecolor="black",
                linewidth=0.8
            )

            self.ax_profile.add_patch(rectangle)

            center = (
                top_depth + layer.thickness / 2
            )

            self.ax_profile.text(
                0.5,
                center,
                f"{layer.name}\n{layer.thickness:.2f} m",
                ha="center",
                va="center",
                fontsize=9
            )

            top_depth += layer.thickness

        water_depth = model.get_water_table_depth()

        total_depth = model.get_total_depth()

        if water_depth <= total_depth:

            self.ax_profile.axhline(
                water_depth,
                color="royalblue",
                linestyle="--",
                linewidth=1.8,
                label="Water Table"
            )

            self.ax_profile.legend(
                loc="lower center",
                fontsize=8
            )

        else:

            self.ax_profile.text(
                0.5, 0.98,
                f"Water table below profile ({water_depth:.2f} m)",
                transform=self.ax_profile.transAxes,
                ha="center",
                va="top",
                fontsize=8,
                color="royalblue",
                wrap=True
            )

        self.ax_profile.set_xlim(0, 1)

        self.ax_profile.set_xticks([])

        self.ax_profile.set_ylabel("Depth (m)")

        self.ax_profile.set_title("Soil Profile")

    def plot_stresses(self, model):

        results = model.calculate_stress_profile()

        depths = [
            row["depth"] for row in results
        ]

        total_stresses = [
            row["total_stress"] for row in results
        ]

        effective_stresses = [
            row["effective_stress"] for row in results
        ]

        pore_pressures = [
            row["pore_pressure"] for row in results
        ]

        self.ax_stress.plot(
            total_stresses,
            depths,
            color="firebrick",
            linewidth=2,
            marker="o",
            markersize=3,
            label="Total Stress"
        )

        self.ax_stress.plot(
            effective_stresses,
            depths,
            color="royalblue",
            linewidth=2,
            marker="o",
            markersize=3,
            label="Effective Stress"
        )

        self.ax_stress.plot(
            pore_pressures,
            depths,
            color="seagreen",
            linewidth=1.8,
            linestyle="--",
            label="Pore Water Pressure"
        )

        for depth in model.get_layer_boundaries():

            self.ax_stress.axhline(
                depth,
                color="gray",
                linestyle=":",
                linewidth=0.7,
                alpha=0.6
            )

        water_depth = model.get_water_table_depth()

        if water_depth <= model.get_total_depth():

            self.ax_stress.axhline(
                water_depth,
                color="royalblue",
                linestyle="--",
                linewidth=0.8,
                alpha=0.5
            )

        self.ax_stress.set_xlim(left=0)

        self.ax_stress.set_xlabel("Stress (kPa)")

        self.ax_stress.set_title("Vertical Stress")

        self.ax_stress.grid(
            True,
            linestyle=":",
            alpha=0.4
        )

        self.ax_stress.legend(
            loc="upper right",
            fontsize=8
        )

    def export_figure(self, filename):

        self.figure.savefig(
            filename,
            dpi=300,
            bbox_inches="tight"
        )
