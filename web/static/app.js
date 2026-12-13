const canvas = document.getElementById("grid");
const ctx = canvas.getContext("2d");
const status = document.getElementById("status");
const generate = document.getElementById("generate");

let points = [];
let selected = new Set();
let mode = "raster";
let center = null;
let radius = 0;
let dragging = false;
let fit = null;
let boundaries = null;
let requestId = 0;

const key = p => p.join(",");
const distance = (a, b) =>
    Math.hypot(a[0] - b[0], a[1] - b[1]);

async function api(path, data) {
    const response = await fetch("/api/" + path, data ? {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify(data)
    } : {});

    const result = await response.json();

    if (!response.ok) {
        throw new Error(
            typeof result.detail === "string"
                ? result.detail : "Invalid input."
        );
    }

    return result;
}

function circle(x, y, r, color, width) {
    if (r === null || r <= 0) return;

    ctx.beginPath();
    ctx.arc(x, y, r, 0, Math.PI * 2);
    ctx.strokeStyle = color;
    ctx.lineWidth = width;
    ctx.stroke();
}

function dot(x, y, r, color) {
    ctx.beginPath();
    ctx.arc(x, y, r, 0, Math.PI * 2);
    ctx.fillStyle = color;
    ctx.fill();
}

function drawPlotFrame() {
    if (!points.length) return;

    const xs = [...new Set(points.map(p => p[0]))];
    const ys = [...new Set(points.map(p => p[1]))];

    const left = xs[0] - 15;
    const right = xs[xs.length - 1] + 15;
    const top = ys[0] - 15;
    const bottom = ys[ys.length - 1] + 15;

    ctx.save();
    ctx.strokeStyle = "#111111";
    ctx.fillStyle = "#111111";
    ctx.lineWidth = 1;
    ctx.font = "10px Arial";

    ctx.strokeRect(left, top, right - left, bottom - top);

    ctx.textAlign = "center";
    ctx.textBaseline = "top";

    xs.forEach((x, i) => {
        if (i % 2 !== 0) return;

        ctx.beginPath();
        ctx.moveTo(x, bottom);
        ctx.lineTo(x, bottom + 5);
        ctx.stroke();
        ctx.fillText(x, x, bottom + 7);
    });

    ctx.textAlign = "right";
    ctx.textBaseline = "middle";

    ys.forEach((y, i) => {
        if (i % 2 !== 0) return;

        ctx.beginPath();
        ctx.moveTo(left - 5, y);
        ctx.lineTo(left, y);
        ctx.stroke();
        ctx.fillText(y, left - 7, y);
    });

    ctx.restore();
}

function draw() {
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    drawPlotFrame();

    if (mode === "raster" && center && radius > 0) {
        const [x, y] = center;

        if (boundaries) {
            circle(x, y, boundaries.inner_radius, "red", 1);
            circle(x, y, boundaries.outer_radius, "red", 1);
        }

        circle(x, y, radius, "blue", 3);
    }

    if (fit && mode === "circle") {
        circle(...fit.center, fit.radius, "red", 3);
    }

    if (fit && mode === "ellipse") {
        ctx.beginPath();
        ctx.ellipse(
            ...fit.center,
            fit.semi_major,
            fit.semi_minor,
            fit.angle,
            0,
            Math.PI * 2
        );
        ctx.strokeStyle = "red";
        ctx.lineWidth = 3;
        ctx.stroke();
    }

    for (const p of points) {
        dot(...p, 7, selected.has(key(p)) ? "blue" : "gray");
    }

    if (mode === "raster" && center && radius > 0) {
        const [x, y] = center;

        ctx.beginPath();
        ctx.moveTo(x, y - radius);
        ctx.lineTo(x, y + radius);
        ctx.strokeStyle = "black";
        ctx.lineWidth = 3;
        ctx.stroke();

        dot(x, y, 5, "red");
    }
}

function position(event) {
    const rect = canvas.getBoundingClientRect();

    return [
        (event.clientX - rect.left) * canvas.width / rect.width,
        (event.clientY - rect.top) * canvas.height / rect.height
    ];
}

function clear() {
    requestId++;
    dragging = false;
    selected.clear();
    center = null;
    radius = 0;
    fit = null;
    boundaries = null;
    status.textContent = "Ready.";
    draw();
}

async function rasterize() {
    const id = ++requestId;

    try {
        const result = await api("rasterize", {center, radius});

        if (id !== requestId || mode !== "raster") return;

        selected = new Set(result.selected.map(key));
        boundaries = result;

        status.textContent =
            `Radius: ${radius.toFixed(2)} | Selected: ${selected.size}`;

        draw();
    } catch (error) {
        if (id === requestId) {
            status.textContent = error.message;
        }
    }
}

canvas.addEventListener("pointerdown", event => {
    if (!points.length || event.button !== 0) return;

    const p = position(event);

    if (mode === "raster") {
        clear();
        center = p;
        dragging = true;
        canvas.setPointerCapture(event.pointerId);
        draw();
        return;
    }

    let nearest = null;
    let minimum = 10;

    for (const point of points) {
        const d = distance(p, point);

        if (d <= minimum) {
            nearest = point;
            minimum = d;
        }
    }

    if (nearest) {
        requestId++;
        const k = key(nearest);

        if (selected.has(k)) {
            selected.delete(k);
        } else {
            selected.add(k);
        }

        fit = null;
        status.textContent = `Selected points: ${selected.size}`;
        draw();
    }
});

canvas.addEventListener("pointermove", event => {
    if (!dragging || mode !== "raster") return;

    radius = distance(center, position(event));
    draw();
    rasterize();
});

canvas.addEventListener("pointerup", event => {
    if (!dragging) return;

    dragging = false;
    radius = distance(center, position(event));
    rasterize();
});

canvas.addEventListener("pointercancel", () => {
    dragging = false;
});

async function generateFit() {
    if (mode === "raster") return;

    const minimum = mode === "circle" ? 3 : 5;

    if (selected.size < minimum) {
        status.textContent = `Select at least ${minimum} points.`;
        return;
    }

    const id = ++requestId;
    const currentMode = mode;

    fit = null;
    draw();

    try {
        const result = await api(
            mode === "circle" ? "fit-circle" : "fit-ellipse",
            {points: points.filter(p => selected.has(key(p)))}
        );

        if (id !== requestId || mode !== currentMode) return;

        fit = result;

        status.textContent = mode === "circle"
            ? `Points: ${selected.size} | Radius: ${fit.radius.toFixed(2)}`
            : `Points: ${selected.size} | Semi-major: ${fit.semi_major.toFixed(2)} | Semi-minor: ${fit.semi_minor.toFixed(2)} | Angle: ${(fit.angle * 180 / Math.PI).toFixed(2)} degrees`;

        draw();
    } catch (error) {
        if (id === requestId) {
            status.textContent = error.message;
        }
    }
}

const instructions = {
    raster: ["Circle Rasterization", "Click and drag to draw a circle."],
    circle: ["Best-Fit Circle", "Select at least three points and press G."],
    ellipse: ["Best-Fit Ellipse", "Select at least five points and press G."]
};

document.querySelectorAll(".tab").forEach(button => {
    button.addEventListener("click", () => {
        mode = button.dataset.mode;

        document.querySelectorAll(".tab").forEach(tab => {
            tab.classList.toggle("active", tab === button);
        });

        document.getElementById("title").textContent =
            instructions[mode][0];

        document.getElementById("instructions").textContent =
            instructions[mode][1];

        generate.disabled = mode === "raster";
        clear();
    });
});

generate.addEventListener("click", generateFit);
document.getElementById("clear").addEventListener("click", clear);

document.addEventListener("keydown", event => {
    if (event.key.toLowerCase() === "g") generateFit();
    if (event.key.toLowerCase() === "c") clear();
});

async function initialize() {
    try {
        const grid = await api("grid");

        points = grid.points;
        canvas.width = grid.width;
        canvas.height = grid.height;

        status.textContent = "Ready. Select a problem to begin.";
        draw();
    } catch (error) {
        status.textContent = "Unable to load grid: " + error.message;
    }
}

initialize();
