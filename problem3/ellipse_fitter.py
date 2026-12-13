from math import sqrt, atan2, hypot, isfinite


def solve_system(matrix, values):
    n = len(values)
    rows = [list(matrix[i]) + [values[i]] for i in range(n)]

    for i in range(n):
        pivot = max(range(i, n), key=lambda j: abs(rows[j][i]))
        rows[i], rows[pivot] = rows[pivot], rows[i]

        if abs(rows[i][i]) < 1e-10:
            raise ValueError("Points do not define a stable ellipse.")

        divisor = rows[i][i]
        rows[i] = [value / divisor for value in rows[i]]

        for j in range(n):
            if j != i:
                factor = rows[j][i]
                rows[j] = [
                    a - factor * b
                    for a, b in zip(rows[j], rows[i])
                ]

    return [row[-1] for row in rows]


class EllipseFitter:
    def fit(self, points):
        points = list(set(points))
        n = len(points)

        if n < 5:
            raise ValueError("Select at least five points.")

        mx = sum(x for x, y in points) / n
        my = sum(y for x, y in points) / n

        scale = sqrt(sum(
            (x - mx)**2 + (y - my)**2
            for x, y in points
        ) / n)

        if scale < 1e-10:
            raise ValueError("Invalid point distribution.")

        matrix = [[0.0] * 5 for _ in range(5)]
        values = [0.0] * 5

        for x, y in points:
            u = (x - mx) / scale
            v = (y - my) / scale

            row = [u*u, u*v, v*v, u, v]

            for i in range(5):
                values[i] += row[i]

                for j in range(5):
                    matrix[i][j] += row[i] * row[j]

        a, b, c, d, e = solve_system(matrix, values)

        det = 4*a*c - b*b

        if det <= 1e-10 or a <= 0 or c <= 0:
            raise ValueError("Selected points do not form a valid ellipse.")

        cx = (b*e - 2*c*d) / det
        cy = (b*d - 2*a*e) / det

        k = 1 - (d*cx + e*cy) / 2

        spread = hypot(a - c, b)
        low = (a + c - spread) / 2
        high = (a + c + spread) / 2

        if k <= 0 or low <= 1e-10:
            raise ValueError("Invalid ellipse dimensions.")

        major = scale * sqrt(k / low)
        minor = scale * sqrt(k / high)

        angle = 0.5 * atan2(-b, c - a)

        result = (
            mx + cx * scale,
            my + cy * scale,
            major,
            minor,
            angle
        )

        if not all(isfinite(value) for value in result):
            raise ValueError("Unstable ellipse result.")

        return result
