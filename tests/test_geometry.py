import unittest

from common.grid import Grid
from common.geometry import distance
from problem1.rasterizer import CircleRasterizer
from problem2.circle_fitter import CircleFitter


class TestGrid(unittest.TestCase):

    def test_total_points(self):
        self.assertEqual(len(Grid().points), 400)

    def test_unique_points(self):
        self.assertEqual(len(set(Grid().points)), 400)

    def test_distance(self):
        self.assertEqual(distance((0, 0), (3, 4)), 5)


class TestRasterizer(unittest.TestCase):

    def setUp(self):
        self.grid = Grid()
        self.rasterizer = CircleRasterizer(self.grid)

    def test_valid_circle(self):
        points = self.rasterizer.rasterize((306, 306), 140)
        self.assertGreater(len(points), 0)

    def test_zero_radius(self):
        self.assertEqual(
            self.rasterizer.rasterize((306, 306), 0), set()
        )

    def test_negative_radius(self):
        self.assertEqual(
            self.rasterizer.rasterize((306, 306), -10), set()
        )

    def test_selected_points(self):
        points = self.rasterizer.rasterize((306, 306), 140)
        self.assertTrue(points.issubset(set(self.grid.points)))

    def test_boundary_radii(self):
        points = self.rasterizer.rasterize((306, 306), 140)
        inner, outer = self.rasterizer.boundary_radii(
            (306, 306), points
        )
        self.assertLessEqual(inner, outer)

    def test_empty_selection(self):
        self.assertEqual(
            self.rasterizer.boundary_radii((306, 306), set()),
            (None, None)
        )


class TestCircleFitter(unittest.TestCase):

    def setUp(self):
        self.fitter = CircleFitter()

    def test_perfect_circle(self):
        points = [(0, 5), (5, 0), (0, -5), (-5, 0)]
        x, y, radius = self.fitter.fit(points)

        self.assertAlmostEqual(x, 0)
        self.assertAlmostEqual(y, 0)
        self.assertAlmostEqual(radius, 5)

    def test_insufficient_points(self):
        with self.assertRaises(ValueError):
            self.fitter.fit([(0, 0), (1, 1)])

    def test_collinear_points(self):
        with self.assertRaises(ValueError):
            self.fitter.fit([(0, 0), (1, 1), (2, 2)])

    def test_shifted_circle(self):
        points = [(10, 25), (15, 20), (10, 15), (5, 20)]
        x, y, radius = self.fitter.fit(points)

        self.assertAlmostEqual(x, 10)
        self.assertAlmostEqual(y, 20)
        self.assertAlmostEqual(radius, 5)


if __name__ == "__main__":
    unittest.main()
