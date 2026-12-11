# AI Assistance and Development Notes

## AI Tool

OpenAI ChatGPT

## Purpose

ChatGPT is used as a development assistant for project planning, class design, GUI design, engineering calculations, Python implementation, debugging, and documentation.

## AI Assistance Log

The entries below summarize the requests and assistance received during the project. They are not verbatim prompt transcripts.

### 1. Project Requirements

Request:

Review the CESG 505 final project instructions and explain the requirements of the available project options.

Assistance:

ChatGPT explained the required deliverables and compared the three available project options.

### 2. Project Selection

Request:

Proceed with Option 1, the Site Model Application.

Assistance:

ChatGPT helped identify the required features and optional features suitable for an individual project.

### 3. GUI Design

Request:

Develop two GUI design options for the Site Model Application.

Assistance:

ChatGPT proposed an integrated dashboard and a tab-based interface. The integrated dashboard was selected for its convenient access to input data and stress plots.

### 4. Class Design

Request:

Develop a class structure for the soil model, engineering calculations, and graphical user interface.

Assistance:

ChatGPT proposed the following classes:

- SoilLayer
- SiteModel
- LayerInputWidget
- LayerTableWidget
- StressPlotWidget
- SummaryDialog
- MainWindow

### 5. Engineering Calculations

Request:

Explain the calculation of total vertical stress, pore water pressure, and effective vertical stress in layered soil.

Assistance:

ChatGPT explained the calculation procedures for soil layers above and below the groundwater table, including cases where the groundwater table intersects a soil layer.

### 6. Project Organization

Request:

Organize the project files and documentation for development using Python, VS Code, Git, and GitHub.

Assistance:

ChatGPT provided a proposed repository structure, required Python libraries, and Git commands.

### 7. Documentation

Request:

Prepare the project design document, GUI object table, development task plan, and design sketches.

Assistance:

ChatGPT generated draft documentation and preliminary GUI sketches for the selected project.

## Verification Plan

AI-assisted code and engineering calculations will be reviewed and tested before final submission.

The application results will be compared with independent hand calculations.

Additional AI assistance will be documented during the implementation and debugging process.

## Implementation and Testing Assistance

### 8. Engineering Model Implementation

Request:

Implement the SoilLayer and SiteModel classes, including
input validation and vertical stress calculations.

Assistance:

ChatGPT generated Python code for managing soil layers,
groundwater conditions, and calculating total stress,
pore water pressure, and effective stress.

### 9. Graphical User Interface

Request:

Implement the selected integrated dashboard using PyQt6
and embedded Matplotlib plots.

Assistance:

ChatGPT generated code for the input widget, layer table,
plot widget, summary dialog, and main application window.

### 10. Export Features

Request:

Implement PNG, PDF, and Excel export features.

Assistance:

ChatGPT generated file export functions using Matplotlib,
Pandas, and OpenPyXL.

### 11. Testing and Verification

Request:

Develop unit tests and manual testing procedures for
different soil profiles and groundwater conditions.

Assistance:

ChatGPT generated 14 unit tests and provided reference
calculations and manual testing procedures.

The application was run locally, and its results were
compared with the reference calculations.

### 12. Final Documentation

Request:

Prepare the README and provide instructions for the
final GitHub commit and submission tag.

Assistance:

ChatGPT generated documentation drafts and Git commands
for preparing the final project submission.
