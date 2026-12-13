# Algorithm Explanation

## 1. Common Grid System

The application generates a 20 x 20 grid containing
400 equally spaced points.

Grid spacing: 28 pixels.
Canvas dimensions: 612 x 612 pixels.

Gray points represent unselected positions.
Blue points represent selected positions.

## 2. Circle Rasterization

The mouse-down position defines the circle center.
Mouse movement determines the radius using Euclidean distance.

    radius = sqrt((x - cx)^2 + (y - cy)^2)

For every grid point, calculate its distance d from
the circle center.

A point is selected when:

    abs(d - radius) <= grid_spacing / 2

The inner and outer radii are calculated using:

    inner_radius = min(selected_distances)
    outer_radius = max(selected_distances)

All three circles share the same center.

Time complexity: O(N)
Space complexity: O(N)

N represents the total number of grid points.

## 3. Best-Fit Circle

The application uses algebraic least-squares fitting.

The general circle equation is:

    (x - cx)^2 + (y - cy)^2 = r^2

The selected coordinates are centered around their mean
to improve numerical stability.

A two-variable linear system is constructed from
the centered coordinates and solved for the circle center.

The radius is then recovered from the fitted parameters.

At least three distinct non-collinear points are needed.

Degenerate configurations are rejected using a
determinant-based validation check.

Time complexity: O(N)
Auxiliary space complexity: O(N)

## 4. Best-Fit Ellipse

The general conic equation is:

    Ax^2 + Bxy + Cy^2 + Dx + Ey + F = 0

The selected coordinates are centered and normalized.

A five-variable least-squares system is constructed
with the constant term fixed to -1.

The system is solved using Gaussian elimination
with partial pivoting.

The resulting coefficients are checked to ensure
that they represent a valid ellipse.

The algorithm calculates:

- Center coordinates
- Semi-major axis
- Semi-minor axis
- Rotation angle

The ellipse is rendered using 360 line segments
and parametric coordinates.

At least five distinct points are required.

Time complexity: O(N)
Auxiliary space complexity: O(N)

## 5. Design Decisions

The mathematical algorithms are separated from
the graphical user interface.

Common grid and geometry utilities are reused
across all three applications.

The ellipse application extends the circle fitting
interface to reuse point-selection and reset logic.

Only Python standard-library modules are used.

## 6. Limitations

Circle rasterization depends on grid spacing.

Circle and ellipse fitting minimize algebraic error
rather than geometric distance.

The ellipse solver validates the resulting conic
but does not enforce constrained optimization.

Poorly distributed points may produce an invalid fit,
which is rejected with an appropriate error message.
