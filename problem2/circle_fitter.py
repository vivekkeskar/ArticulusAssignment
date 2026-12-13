from math import sqrt


class CircleFitter:
    def fit(self, points):
        points = list(points)

        if len(points) < 3:
            raise ValueError("Select at least three points.")

        n = len(points)
        mean_x = sum(x for x, y in points) / n
        mean_y = sum(y for x, y in points) / n

        suu = svv = suv = 0.0
        suz = svz = 0.0

        for x, y in points:
            u = x - mean_x
            v = y - mean_y
            z = u * u + v * v

            suu += u * u
            svv += v * v
            suv += u * v
            suz += u * z
            svz += v * z

        determinant = suu * svv - suv * suv

        if abs(determinant) <= 1e-12 * (suu + svv) ** 2:
            raise ValueError("Selected points are collinear.")

        uc = (svv * suz - suv * svz) / (2 * determinant)
        vc = (suu * svz - suv * suz) / (2 * determinant)

        center_x = mean_x + uc
        center_y = mean_y + vc

        radius = sqrt(
            uc * uc + vc * vc + (suu + svv) / n
        )

        return center_x, center_y, radius
