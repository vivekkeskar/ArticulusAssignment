import unittest
from math import sin, cos, pi

from problem3.ellipse_fitter import EllipseFitter


class TestEllipseFitter(unittest.TestCase):

    def setUp(self):
        self.fitter = EllipseFitter()

    def test_horizontal_ellipse(self):
        points = [
            (100 + 80*cos(i*pi/4), 100 + 40*sin(i*pi/4))
            for i in range(8)
        ]

        x, y, major, minor, angle = self.fitter.fit(points)

        self.assertAlmostEqual(x, 100)
        self.assertAlmostEqual(y, 100)
        self.assertAlmostEqual(major, 80)
        self.assertAlmostEqual(minor, 40)

    def test_vertical_ellipse(self):
        points = [
            (100 + 40*cos(i*pi/4), 100 + 80*sin(i*pi/4))
            for i in range(8)
        ]

        x, y, major, minor, angle = self.fitter.fit(points)

        self.assertAlmostEqual(x, 100)
        self.assertAlmostEqual(y, 100)
        self.assertAlmostEqual(major, 80)
        self.assertAlmostEqual(minor, 40)

    def test_rotated_ellipse(self):
        angle = pi / 4
        points = []

        for i in range(12):
            t = i * pi / 6
            x = 80 * cos(t)
            y = 40 * sin(t)

            points.append((
                100 + x*cos(angle) - y*sin(angle),
                100 + x*sin(angle) + y*cos(angle)
            ))

        x, y, major, minor, rotation = self.fitter.fit(points)

        self.assertAlmostEqual(x, 100)
        self.assertAlmostEqual(y, 100)
        self.assertAlmostEqual(major, 80)
        self.assertAlmostEqual(minor, 40)
        self.assertAlmostEqual(cos(2*rotation), cos(2*angle))
        self.assertAlmostEqual(sin(2*rotation), sin(2*angle))

    def test_insufficient_points(self):
        with self.assertRaises(ValueError):
            self.fitter.fit([(0, 0), (1, 1), (2, 2)])

    def test_collinear_points(self):
        with self.assertRaises(ValueError):
            self.fitter.fit([(i, i) for i in range(6)])

    def test_circular_ellipse(self):
        points = [
            (50*cos(i*pi/4), 50*sin(i*pi/4))
            for i in range(8)
        ]

        x, y, major, minor, angle = self.fitter.fit(points)

        self.assertAlmostEqual(major, 50)
        self.assertAlmostEqual(minor, 50)


if __name__ == "__main__":
    unittest.main()
