from common.geometry import distance


class CircleRasterizer:
    def __init__(self, grid):
        self.grid = grid

    def rasterize(self, center, radius):
        if radius <= 0:
            return set()

        tolerance = self.grid.spacing / 2

        return {
            point
            for point in self.grid.points
            if abs(distance(center, point) - radius) <= tolerance
        }

    def boundary_radii(self, center, selected_points):
        if not selected_points:
            return None, None

        distances = [
            distance(center, point)
            for point in selected_points
        ]

        return min(distances), max(distances)
