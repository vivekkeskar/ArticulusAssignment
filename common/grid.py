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
        canvas.delete("plot_frame")

        left = self.margin - 15
        top = self.margin - 15
        right = self.width - self.margin + 15
        bottom = self.height - self.margin + 15

        canvas.create_rectangle(
            left, top, right, bottom,
            outline="black", width=1,
            tags="plot_frame"
        )

        for col in range(0, self.cols, 2):
            x = self.margin + col * self.spacing

            canvas.create_line(
                x, bottom, x, bottom + 5,
                tags="plot_frame"
            )

            canvas.create_text(
                x, bottom + 13,
                text=str(x),
                font=("Arial", 8),
                tags="plot_frame"
            )

        for row in range(0, self.rows, 2):
            y = self.margin + row * self.spacing

            canvas.create_line(
                left - 5, y, left, y,
                tags="plot_frame"
            )

            canvas.create_text(
                left - 7, y,
                text=str(y),
                anchor="e",
                font=("Arial", 8),
                tags="plot_frame"
            )

        for x, y in self.points:
            color = "#0000ff" if (x, y) in selected else "#808080"

            canvas.create_oval(
                x - 7, y - 7,
                x + 7, y + 7,
                fill=color,
                outline="",
                tags="grid"
            )
