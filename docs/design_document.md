# CESG 505 – Final Exam Project
## Site Model Application

## 1. Project Description

The purpose of this project is to develop a Python-based graphical
application for modeling soil layers and calculating vertical stresses
within a soil profile.

The application will allow users to define multiple soil layers with
different thicknesses and unit weights, specify the groundwater table,
and visualize the distribution of total and effective vertical stresses.

The project will be completed individually using PyQt6, NumPy,
Matplotlib, Pandas, and OpenPyXL.

## 2. Project Deliverables

### Required Features

- Add an arbitrary number of soil layers.
- Remove any selected soil layer.
- Display soil layer properties in a table.
- Specify the groundwater table depth.
- Calculate total vertical stress.
- Calculate pore water pressure.
- Calculate effective vertical stress.
- Visualize the soil profile and groundwater table.
- Plot stress distributions using embedded Matplotlib.
- Export the current figure as a PNG file.
- Export the current figure as a PDF file.

### Additional Features

- Export soil properties and stress results to Excel.
- Display a summary of the soil profile.
- Automatically update plots when model properties change.
- Validate user inputs.
- Provide an About dialog.

## 3. Engineering Background

The soil profile consists of multiple horizontal soil layers.
Each layer is defined by its thickness, natural unit weight,
and saturated unit weight.

The depth coordinate is positive downward from the ground surface.

Total vertical stress is calculated by summing the weight of
the soil above the point of interest.

Above the groundwater table, the natural unit weight is used.
Below the groundwater table, the saturated unit weight is used.

Pore water pressure is calculated assuming hydrostatic conditions:

    u = gamma_w * max(0, z - zw)

where:

- gamma_w = 9.81 kN/m^3
- z = depth below the ground surface (m)
- zw = groundwater table depth (m)

Effective vertical stress is calculated as:

    effective stress = total stress - pore water pressure

The groundwater table may intersect a soil layer. In this case,
the layer is divided into two portions for stress calculations.

The model assumes horizontal soil layers, hydrostatic groundwater
conditions, and no external surface loading.

## 4. GUI Design Options

### Design A – Integrated Dashboard

The main window contains three main components:

- Soil layer input panel.
- Soil layer information table.
- Soil profile and stress visualization.

All components are visible within a single window.
The plots are updated when the soil model changes.

### Design B – Tab-based Interface

The application is divided into separate tabs:

- Layer Input
- Layer Information
- Stress Analysis

The tab-based interface provides more space for individual
components but requires users to switch between tabs.

### Selected Design

Design A is selected because it allows users to modify the soil
model and immediately observe the corresponding stress results
without switching between different windows.

## 5. Class Design

### 5.1 SoilLayer

Description:

Stores the physical properties of an individual soil layer.

Instance variables:

- name: Name of the soil layer.
- thickness: Thickness of the layer in meters.
- unit_weight: Natural unit weight in kN/m^3.
- saturated_unit_weight: Saturated unit weight in kN/m^3.

Methods:

- __init__(name, thickness, unit_weight, saturated_unit_weight)
- get_name()
- get_thickness()
- get_unit_weight()
- get_saturated_unit_weight()
- validate()

### 5.2 SiteModel

Description:

Manages the soil layers and groundwater conditions.
Performs all vertical stress calculations independently of the GUI.

Instance variables:

- layers: List of SoilLayer objects.
- water_table_depth: Groundwater table depth in meters.
- water_unit_weight: Unit weight of water.

Methods:

- __init__()
- add_layer(layer)
- remove_layer(index)
- get_layers()
- set_water_table_depth(depth)
- get_water_table_depth()
- get_total_depth()
- get_layer_boundaries()
- calculate_total_stress(depth)
- calculate_pore_pressure(depth)
- calculate_effective_stress(depth)
- calculate_stress_profile()
- get_summary()

### 5.3 LayerInputWidget

Parent class: QWidget

Description:

Provides input fields for defining a new soil layer and
specifying the groundwater table depth.

Instance variables:

- LE_name: Soil layer name input.
- DSB_thickness: Layer thickness input.
- DSB_unit_weight: Natural unit weight input.
- DSB_saturated_unit_weight: Saturated unit weight input.
- DSB_water_table: Groundwater table depth input.
- PB_add: Add Layer button.
- PB_remove: Remove Layer button.

Methods:

- __init__()
- initUI()
- get_layer_data()
- clear_inputs()
- emit_layer_data()

Signals:

- layer_added
- remove_requested
- water_table_changed

### 5.4 LayerTableWidget

Parent class: QWidget

Description:

Displays the current soil layers and allows users to select
a layer for removal.

Instance variables:

- TW_layers: Table containing soil layer information.

Methods:

- __init__()
- initUI()
- update_table(layers)
- get_selected_index()

### 5.5 StressPlotWidget

Parent class: QWidget

Description:

Displays the soil profile, groundwater table, and stress
distributions using embedded Matplotlib.

Instance variables:

- figure: Matplotlib Figure object.
- canvas: Matplotlib FigureCanvas object.
- ax_profile: Soil profile axes.
- ax_stress: Stress distribution axes.

Methods:

- __init__()
- initUI()
- update_plot(model)
- plot_soil_profile(model)
- plot_stresses(model)
- export_figure(filename)

### 5.6 SummaryDialog

Parent class: QDialog

Description:

Displays summary information about the current soil model.

Instance variables:

- model: Current SiteModel object.
- LB_summary: Label displaying summary information.
- PB_close: Close button.

Methods:

- __init__(model)
- initUI()
- update_summary()

### 5.7 MainWindow

Parent class: QMainWindow

Description:

Controls the main application window and coordinates
communication between the model and GUI components.

Instance variables:

- model: SiteModel object.
- input_widget: LayerInputWidget object.
- table_widget: LayerTableWidget object.
- plot_widget: StressPlotWidget object.
- action_export_png: PNG export menu action.
- action_export_pdf: PDF export menu action.
- action_export_excel: Excel export menu action.
- action_summary: Model summary menu action.
- action_about: About menu action.

Methods:

- __init__()
- initUI()
- create_menus()
- connect_signals()
- add_layer(layer)
- remove_layer()
- update_water_table(depth)
- update_views()
- export_png()
- export_pdf()
- export_excel()
- show_summary()
- show_about()

## 6. Class Relationships

```mermaid
classDiagram
    QWidget <|-- LayerInputWidget
    QWidget <|-- LayerTableWidget
    QWidget <|-- StressPlotWidget
    QDialog <|-- SummaryDialog
    QMainWindow <|-- MainWindow

    MainWindow *-- SiteModel
    MainWindow *-- LayerInputWidget
    MainWindow *-- LayerTableWidget
    MainWindow *-- StressPlotWidget
    SiteModel *-- SoilLayer
    MainWindow ..> SummaryDialog
    StressPlotWidget ..> SiteModel
    SummaryDialog ..> SiteModel
```

The calculation model is separated from the graphical interface.
This makes the engineering calculations easier to test and
allows the GUI to be modified without changing the calculation logic.

## 7. Signal and Slot Design

| User Action | Signal | Connected Method |
|---|---|---|
| Add layer | layer_added | add_layer() |
| Remove layer | remove_requested | remove_layer() |
| Change groundwater depth | water_table_changed | update_water_table() |
| Export PNG | triggered | export_png() |
| Export PDF | triggered | export_pdf() |
| Export Excel | triggered | export_excel() |
| Show summary | triggered | show_summary() |
| Show About | triggered | show_about() |

Whenever the model changes, MainWindow calls update_views()
to refresh both the soil layer table and the stress plots.

## 8. Data Flow

```mermaid
flowchart TD
    A[User Input] --> B[LayerInputWidget]
    B --> C[MainWindow]
    C --> D[SiteModel]
    D --> E[Stress Calculations]
    E --> F[StressPlotWidget]
    D --> G[LayerTableWidget]
    D --> H[SummaryDialog]
    D --> I[Excel Export]
    F --> J[PNG and PDF Export]
```

## 9. Input Validation

The application will check that:

- The soil layer name is not empty.
- Layer thickness is greater than zero.
- Natural unit weight is greater than zero.
- Saturated unit weight is not less than natural unit weight.
- Saturated unit weight is greater than the unit weight of water.
- Groundwater table depth is non-negative.
- A valid layer is selected before removal.

A groundwater table below the bottom of the soil profile
is allowed and represents an entirely unsaturated profile
within the modeled depth.

## 10. Testing Plan

The following conditions will be tested:

1. A single soil layer without groundwater within the profile.
2. A fully saturated soil profile.
3. Multiple soil layers with different unit weights.
4. A groundwater table located within a soil layer.
5. A groundwater table located at a layer boundary.
6. Adding and removing soil layers.
7. Removing all soil layers.
8. Invalid user inputs.
9. PNG, PDF, and Excel export.

Calculated stresses will be compared with hand calculations
to verify the accuracy of the numerical results.

## 11. Project Development

Git will be used for version control throughout development.

The implementation will begin with the soil layer class and
the site model class. The engineering calculations will be
tested before integration with the graphical interface.

The GUI, visualization, and export features will then be
implemented and tested individually.

The final version will be committed and tagged as:

    final_project_submission

## 12. GUI Design Sketches

### Design A - Integrated Dashboard (Selected)

![Design A](design_option_A.png)

### Design B - Tab-based Interface

![Design B](design_option_B.png)

### Additional Dialogs

![Dialog Sketches](dialog_sketches.png)

## 13. Final Implementation Notes

The integrated dashboard design was implemented.

During implementation, several additional components
and methods were introduced:

- SiteModel.validate_depth(depth): Validates calculation depths.
- StressPlotWidget.toolbar: Provides Matplotlib navigation.
- SummaryDialog.scroll_area: Supports longer soil layer lists.
- MainWindow.export_plot(): Provides a shared method for
  PNG and PDF export.

The final application uses the File menu for export functions
and the View menu for the model summary.

The engineering calculations remain independent of the GUI.

## 14. Verification Example

A three-layer soil profile was used to verify the application.

| Layer | Thickness (m) | Natural Unit Weight | Saturated Unit Weight |
|---|---:|---:|---:|
| Sand | 3 | 18 | 20 |
| Clay | 4 | 17 | 19 |
| Gravel | 3 | 19 | 21 |

Groundwater table depth: 2.00 m.

| Result | Reference Value | Application Result |
|---|---:|---:|
| Total Depth (m) | 10.00 | 10.00 |
| Total Stress (kPa) | 195.00 | 195.00 |
| Pore Water Pressure (kPa) | 78.48 | 78.48 |
| Effective Stress (kPa) | 116.52 | 116.52 |

The application results agree with the reference
calculations for this example.
