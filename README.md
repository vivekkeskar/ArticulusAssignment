# Articulus - Computational Geometry Assignment

A Python desktop application for circle rasterization,
best-fit circle estimation, and best-fit ellipse estimation
using an interactive two-dimensional grid.

## Overview

The project consists of two mandatory problems and one
optional extra-credit problem. Each application can be
executed independently and shares common grid and geometry
utilities.

## Technology Stack

- Python 3.12
- Tkinter
- Python Math Module
- Object-Oriented Programming
- Unittest
- Git

No external Python packages are required.

## Project Structure

    ArticulusAssignment/
    |-- common/
    |   |-- grid.py
    |   |-- geometry.py
    |-- problem1/
    |   |-- main.py
    |   |-- rasterizer.py
    |-- problem2/
    |   |-- main.py
    |   |-- circle_fitter.py
    |-- problem3/
    |   |-- main.py
    |   |-- ellipse_fitter.py
    |-- tests/
    |   |-- test_geometry.py
    |   |-- test_ellipse.py
    |-- docs/
    |-- README.md
    |-- .gitignore

## Setup

Install Python 3.12 with Tkinter support.

Open a terminal in the project directory.

Create a virtual environment:

    python -m venv .venv

Activate it on Windows PowerShell:

    .\.venv\Scripts\Activate.ps1

## Problem 1 - Circle Rasterization

Run:

    python -m problem1.main

### Controls

- Press the left mouse button to establish the circle center.
- Drag the mouse to adjust the radius.
- Release the mouse button to finish drawing.
- Start a new drag to reset the previous circle.

### Algorithm

The Euclidean distance between the circle center and each
grid point is calculated. Points within a radial tolerance
of half the grid spacing are selected.

The minimum and maximum distances of selected points
determine the inner and outer concentric circles.

## Problem 2 - Best-Fit Circle

Run:

    python -m problem2.main

### Controls

- Click a grid point to select or deselect it.
- Press G to generate the fitted circle.
- Press C to clear the grid.

### Algorithm

The circle parameters are estimated using algebraic
least-squares fitting with centered coordinates.

At least three non-collinear points are required.

## Problem 3 - Best-Fit Ellipse

Run:

    python -m problem3.main

### Controls

- Select at least five distinct grid points.
- Press G to generate the fitted ellipse.
- Press C to clear the grid.

### Algorithm

The ellipse is estimated using normalized algebraic
least-squares fitting and Gaussian elimination with
partial pivoting.

The resulting conic coefficients are validated before
calculating the center, semi-major axis, semi-minor axis,
and rotation angle.

The ellipse is rendered using parametric coordinates.

## Testing

Run the automated test suite:

    python -m unittest discover -s tests -v

### Test Results

| Module | Tests | Passed |
|---|---:|---:|
| Grid and Geometry | 3 | 3 |
| Circle Rasterization | 6 | 6 |
| Best-Fit Circle | 4 | 4 |
| Best-Fit Ellipse | 6 | 6 |
| Total | 19 | 19 |

Recorded execution time: 0.016 seconds.

All 19 automated tests passed on December 13, 2026.

## Known Limitations

- The rasterization result depends on grid resolution.
- Circle fitting minimizes algebraic rather than geometric error.
- Ellipse fitting may reject poorly distributed points.
- The ellipse solver does not enforce a constrained optimization.
- The applications use a fixed-size 20 x 20 grid.

## Development Environment

- Operating System: Windows
- Python Version: 3.12.10
- Editor: Visual Studio Code

## Conclusion

The project demonstrates interactive computer graphics,
computational geometry, numerical methods, modular software
design, and automated testing using Python.

## Application Screenshots

### Problem 1 - Circle Rasterization

![Circle Rasterization](docs/screenshots/problem1.png)

### Problem 2 - Best-Fit Circle

![Best-Fit Circle](docs/screenshots/problem2.png)

### Problem 3 - Best-Fit Ellipse

![Best-Fit Ellipse](docs/screenshots/problem3.png)
