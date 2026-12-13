import tkinter as tk
from math import sin, cos, pi, degrees

from problem2.main import CircleFittingApp
from problem3.ellipse_fitter import EllipseFitter


class EllipseFittingApp(CircleFittingApp):
    def __init__(self, root):
        super().__init__(root)

        self.root.title("Best-Fit Ellipse")
        self.fitter = EllipseFitter()

        self.status.set(
            "Select at least 5 points | G: Generate | C: Clear"
        )

    def generate_circle(self, event=None):
        self.canvas.delete("fit")

        try:
            cx, cy, major, minor, angle = self.fitter.fit(
                self.selected
            )
        except ValueError as error:
            self.status.set(str(error))
            return

        coordinates = []

        for i in range(361):
            t = 2 * pi * i / 360

            x = major * cos(t)
            y = minor * sin(t)

            rotated_x = x * cos(angle) - y * sin(angle)
            rotated_y = x * sin(angle) + y * cos(angle)

            coordinates.extend([
                cx + rotated_x,
                cy + rotated_y
            ])

        self.canvas.create_line(
            *coordinates,
            fill="#ff0000",
            width=3,
            tags="fit"
        )

        self.canvas.tag_raise("grid")

        self.status.set(
            f"Points: {len(self.selected)} | "
            f"Major: {major:.1f} | "
            f"Minor: {minor:.1f} | "
            f"Angle: {degrees(angle):.1f} deg"
        )

    def clear(self, event=None):
        super().clear(event)

        self.status.set(
            "Select at least 5 points | G: Generate | C: Clear"
        )


def main():
    root = tk.Tk()
    EllipseFittingApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
