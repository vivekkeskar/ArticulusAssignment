import tkinter as tk

from common.grid import Grid
from common.geometry import distance
from problem2.circle_fitter import CircleFitter


class CircleFittingApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Best-Fit Circle")
        self.root.resizable(False, False)

        self.grid = Grid()
        self.fitter = CircleFitter()
        self.selected = set()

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
            value="Select points | G: Generate | C: Clear"
        )

        tk.Label(
            root,
            textvariable=self.status,
            font=("Segoe UI", 10),
            pady=10
        ).pack(fill="x")

        self.grid.draw(self.canvas)

        self.canvas.bind("<Button-1>", self.toggle_point)

        self.root.bind("<KeyPress-g>", self.generate_circle)
        self.root.bind("<KeyPress-G>", self.generate_circle)
        self.root.bind("<KeyPress-c>", self.clear)
        self.root.bind("<KeyPress-C>", self.clear)

    def toggle_point(self, event):
        position = (event.x, event.y)

        nearest = min(
            self.grid.points,
            key=lambda point: distance(point, position)
        )

        if distance(nearest, position) > 10:
            return

        if nearest in self.selected:
            self.selected.remove(nearest)
        else:
            self.selected.add(nearest)

        self.canvas.delete("fit")
        self.grid.draw(self.canvas, self.selected)

        self.status.set(
            f"Selected points: {len(self.selected)} | "
            "G: Generate | C: Clear"
        )

    def generate_circle(self, event=None):
        self.canvas.delete("fit")

        try:
            cx, cy, radius = self.fitter.fit(self.selected)
        except ValueError as error:
            self.status.set(str(error))
            return

        self.canvas.create_oval(
            cx - radius,
            cy - radius,
            cx + radius,
            cy + radius,
            outline="#ff0000",
            width=3,
            tags="fit"
        )

        self.canvas.tag_raise("grid")

        self.status.set(
            f"Points: {len(self.selected)} | "
            f"Radius: {radius:.2f} px | "
            f"Center: ({cx:.1f}, {cy:.1f})"
        )

    def clear(self, event=None):
        self.selected.clear()
        self.canvas.delete("fit")
        self.grid.draw(self.canvas)

        self.status.set(
            "Select points | G: Generate | C: Clear"
        )


def main():
    root = tk.Tk()
    CircleFittingApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
