# GUI Object Table

## Selected Design: Integrated Dashboard (Design A)

## 1. MainWindow

| Object | Object Type | Variable Name | Description |
|---|---|---|---|
| Main window | QMainWindow | MainWindow | Main application window |
| Central widget | QWidget | central_widget | Container for GUI components |
| Main layout | QHBoxLayout | main_layout | Arranges left and right panels |
| Right layout | QVBoxLayout | right_layout | Arranges table and plots |
| Input panel | LayerInputWidget | input_widget | Soil layer and groundwater input |
| Layer table | LayerTableWidget | table_widget | Displays soil layer information |
| Plot panel | StressPlotWidget | plot_widget | Displays soil profile and stresses |
| Menu bar | QMenuBar | menu_bar | Contains application menus |
| File menu | QMenu | menu_file | Contains export and exit actions |
| View menu | QMenu | menu_view | Contains model summary action |
| Help menu | QMenu | menu_help | Contains About action |
| Export PNG | QAction | action_export_png | Exports figure as PNG |
| Export PDF | QAction | action_export_pdf | Exports figure as PDF |
| Export Excel | QAction | action_export_excel | Exports model and stress data |
| Exit | QAction | action_exit | Closes the application |
| Model Summary | QAction | action_summary | Opens model summary dialog |
| About | QAction | action_about | Displays application information |
| Status bar | QStatusBar | status_bar | Displays application messages |

## 2. LayerInputWidget

| Object | Object Type | Variable Name | Description |
|---|---|---|---|
| Input layout | QVBoxLayout | main_layout | Organizes input controls |
| Layer properties group | QGroupBox | GB_layer | Contains layer properties |
| Properties layout | QFormLayout | form_layout | Arranges labels and input fields |
| Layer name | QLineEdit | LE_name | Soil layer name |
| Thickness | QDoubleSpinBox | DSB_thickness | Layer thickness in m |
| Natural unit weight | QDoubleSpinBox | DSB_unit_weight | Natural unit weight in kN/m³ |
| Saturated unit weight | QDoubleSpinBox | DSB_saturated_unit_weight | Saturated unit weight in kN/m³ |
| Add Layer | QPushButton | PB_add | Adds a new soil layer |
| Remove Layer | QPushButton | PB_remove | Removes the selected layer |
| Groundwater group | QGroupBox | GB_water | Contains groundwater controls |
| Groundwater layout | QFormLayout | water_layout | Organizes groundwater controls |
| Water table depth | QDoubleSpinBox | DSB_water_table | Groundwater depth in m |

## 3. LayerTableWidget

| Object | Object Type | Variable Name | Description |
|---|---|---|---|
| Table layout | QVBoxLayout | main_layout | Contains the layer table |
| Table title | QLabel | LB_title | Displays table heading |
| Soil layer table | QTableWidget | TW_layers | Displays all soil layers |

The table contains the following columns:

- Layer ID
- Layer Name
- Thickness (m)
- Natural Unit Weight (kN/m³)
- Saturated Unit Weight (kN/m³)
- Top Depth (m)
- Bottom Depth (m)

## 4. StressPlotWidget

| Object | Object Type | Variable Name | Description |
|---|---|---|---|
| Plot layout | QVBoxLayout | main_layout | Contains the plotting components |
| Figure | Figure | figure | Matplotlib figure |
| Figure canvas | FigureCanvasQTAgg | canvas | Embeds the figure in PyQt6 |
| Soil profile axes | Axes | ax_profile | Displays soil layers and water table |
| Stress axes | Axes | ax_stress | Displays vertical stress distributions |
| Navigation toolbar | NavigationToolbar2QT | toolbar | Provides zoom, pan, and reset controls |

## 5. SummaryDialog

| Object | Object Type | Variable Name | Description |
|---|---|---|---|
| Summary dialog | QDialog | SummaryDialog | Displays model information |
| Dialog layout | QVBoxLayout | main_layout | Organizes dialog components |
| Summary label | QLabel | LB_summary | Displays numerical results |
| Close button | QPushButton | PB_close | Closes the summary dialog |

## 6. Standard Dialogs

| Object | Object Type | Variable Name | Description |
|---|---|---|---|
| Save file dialog | QFileDialog | Not persistent | Selects export file location |
| Warning dialog | QMessageBox | Not persistent | Displays invalid input warnings |
| About dialog | QMessageBox | Not persistent | Displays application information |
| Scroll area | QScrollArea | scroll_area | Supports scrolling through summary results |

## 7. Naming Conventions

The following naming conventions are used in this project:

- LE: QLineEdit
- DSB: QDoubleSpinBox
- PB: QPushButton
- LB: QLabel
- TW: QTableWidget
- GB: QGroupBox
- action: QAction

These conventions make GUI objects easier to identify and
maintain throughout the implementation.
