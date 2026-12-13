class Grid:
    def __init__(self, rows=20, cols=20, spacing=28, margin=40):
        self.rows = rows
        self.cols = cols
        self.spacing = spacing
        self.margin = margin

        self.points = [
            (margin + col * spacing, margin + row * spacing)
            for row in range(rows)
            for col in range(cols)
        ]

    @property
    def width(self):
        return 2 * self.margin + (self.cols - 1) * self.spacing

    @property
    def height(self):
        return 2 * self.margin + (self.rows - 1) * self.spacing

    def draw(self, canvas, selected=None):
        selected = set() if selected is None else selected

        canvas.delete("grid")

        for x, y in self.points:
            color = "#0000ff" if (x, y) in selected else "#808080"

            canvas.create_oval(
                x - 7, y - 7,
                x + 7, y + 7,
                fill=color,
                outline="",
                tags="grid"
            )
