# Site Model Application

CESG 505 - Final Exam Project  
University of Washington  
Autumn 2026  
Option 1 - Individual Project

## Overview

This application provides a graphical interface for creating
layered soil profiles and calculating vertical stresses under
different groundwater conditions.

The application was developed using Python, PyQt6, Matplotlib,
Pandas, and OpenPyXL.

## Features

- Add and remove soil layers.
- Define layer thickness and soil unit weights.
- Adjust the groundwater table depth.
- Display soil layer properties in a table.
- Calculate total vertical stress.
- Calculate pore water pressure.
- Calculate effective vertical stress.
- Visualize soil profiles and stress distributions.
- Automatically update plots when model properties change.
- Zoom and pan within the generated plots.
- Export figures to PNG and PDF.
- Export soil properties and stress results to Excel.
- Display a model summary.
- Validate user inputs.

## Installation

Install the required Python packages:

    python -m pip install -r requirements.txt

## Running the Application

Run the following command from the project directory:

    python main.py

## How to Use

1. Enter the soil layer name, thickness, natural unit weight,
   and saturated unit weight.
2. Click Add Layer to add the layer to the soil profile.
3. Repeat the process to define additional layers.
4. Specify the groundwater table depth.
5. Review the soil profile and stress distributions.
6. Select a layer and click Remove Selected Layer to remove it.
7. Use the File menu to export results.
8. Use View > Model Summary to view numerical results.

## Engineering Assumptions

- Soil layers are horizontal.
- Depth is measured downward from the ground surface.
- Groundwater pressure follows hydrostatic conditions.
- Natural unit weight is used above the groundwater table.
- Saturated unit weight is used below the groundwater table.
- The unit weight of water is 9.81 kN/m³.
- External surface loads, seepage, and capillary effects are
  not included.

## Example

| Layer | Thickness (m) | Natural Unit Weight | Saturated Unit Weight |
|---|---:|---:|---:|
| Sand | 3 | 18 | 20 |
| Clay | 4 | 17 | 19 |
| Gravel | 3 | 19 | 21 |

Unit weights are expressed in kN/m³.

For a groundwater table depth of 2 m, the calculated stresses
at the bottom of the 10 m soil profile are:

| Result | Value |
|---|---:|
| Total Vertical Stress | 195.00 kPa |
| Pore Water Pressure | 78.48 kPa |
| Effective Vertical Stress | 116.52 kPa |

## Project Structure

- main.py: Application entry point.
- main_window.py: Main window and application controller.
- soil_layer.py: Individual soil layer class.
- site_model.py: Soil model and stress calculations.
- layer_input_widget.py: Soil layer input controls.
- layer_table_widget.py: Soil layer information table.
- stress_plot_widget.py: Soil and stress visualization.
- summary_dialog.py: Model summary dialog.
- tests/: Engineering calculation tests.
- docs/: Project design and development documentation.

## Testing

Run the unit tests using:

    python -m unittest discover -s tests -v

The tests cover stress calculations, groundwater conditions,
layer management, empty models, and invalid inputs.

## Documentation

- [Design Document](docs/design_document.md)
- [GUI Object Table](docs/gui_object_table.md)
- [Task Plan](docs/task_plan.md)
- [AI Assistance Log](docs/ai_prompts.md)
- [GUI Design A](docs/design_option_A.png)
- [GUI Design B](docs/design_option_B.png)

## AI Assistance

ChatGPT was used to assist with project planning, class design,
code implementation, documentation, and testing procedures.

Details are provided in the AI assistance log.

## Version

Version 1.0 - Final Exam Project Submission
