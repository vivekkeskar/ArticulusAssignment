from math import hypot


def distance(point1, point2):
    return hypot(
        point2[0] - point1[0],
        point2[1] - point1[1]
    )
