import tkinter as tk

from common.grid import Grid
from common.geometry import distance
from problem1.rasterizer import CircleRasterizer


class RasterizationApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Circle Rasterization")
        self.root.resizable(False, False)

        self.grid = Grid()
        self.rasterizer = CircleRasterizer(self.grid)
        self.center = None

        legend = tk.Frame(
            root, bg="white",
            highlightbackground="black",
            highlightthickness=1
        )
        legend.pack(pady=(10, 0))

        for color, label in [
            ("#808080", "Grid points"),
            ("#0000ff", "Selected points"),
            ("#ff0000", "Boundary / Fit")
        ]:
            tk.Label(
                legend,
                text=label,
                fg=color,
                bg="white",
                font=("Segoe UI", 9),
                padx=10,
                pady=5
            ).pack(side="left")

        self.canvas = tk.Canvas(
            root,
            width=self.grid.width,
            height=self.grid.height,
            bg="white",
            highlightthickness=0
        )
        self.canvas.pack()

        self.status = tk.StringVar(
            value="Click and drag to draw a circle."
        )

        tk.Label(
            root,
            textvariable=self.status,
            font=("Segoe UI", 10),
            pady=10
        ).pack(fill="x")

        self.grid.draw(self.canvas)

        self.canvas.bind("<Button-1>", self.on_press)
        self.canvas.bind("<B1-Motion>", self.on_drag)
        self.canvas.bind("<ButtonRelease-1>", self.on_release)

    def on_press(self, event):
        self.center = (event.x, event.y)
        self.canvas.delete("circle")
        self.grid.draw(self.canvas)
        self.status.set("Drag to adjust the radius.")

    def on_drag(self, event):
        if self.center is None:
            return

        radius = distance(self.center, (event.x, event.y))
        self.render_circle(radius)

    def on_release(self, event):
        if self.center is not None:
            radius = distance(self.center, (event.x, event.y))
            self.render_circle(radius)
            self.center = None

    def draw_circle(self, radius, color, width):
        x, y = self.center

        self.canvas.create_oval(
            x - radius,
            y - radius,
            x + radius,
            y + radius,
            outline=color,
            width=width,
            tags="circle"
        )

    def render_circle(self, radius):
        self.canvas.delete("circle")

        selected = self.rasterizer.rasterize(
            self.center, radius
        )

        self.grid.draw(self.canvas, selected)

        if radius <= 0:
            self.status.set("Drag to draw a circle.")
            return

        inner, outer = self.rasterizer.boundary_radii(
            self.center, selected
        )

        if inner is not None:
            self.draw_circle(inner, "#dc2626", 1)
            self.draw_circle(outer, "#dc2626", 1)

        self.draw_circle(radius, "#2563eb", 3)
        self.canvas.tag_raise("grid")

        x, y = self.center

        self.canvas.create_line(
            x, y - radius,
            x, y + radius,
            fill="black",
            width=3,
            tags="circle"
        )

        self.canvas.create_oval(
            x - 5, y - 5,
            x + 5, y + 5,
            fill="red",
            outline="",
            tags="circle"
        )

        self.status.set(
            f"Radius: {radius:.2f} px | "
            f"Selected points: {len(selected)}"
        )


def main():
    root = tk.Tk()
    RasterizationApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
