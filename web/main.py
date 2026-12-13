from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from common.grid import Grid
from problem1.rasterizer import CircleRasterizer
from problem2.circle_fitter import CircleFitter
from problem3.ellipse_fitter import EllipseFitter


app = FastAPI(
    title="Articulus Geometry Demo",
    version="1.0.0"
)

grid = Grid()
rasterizer = CircleRasterizer(grid)
circle_fitter = CircleFitter()
ellipse_fitter = EllipseFitter()


class RasterRequest(BaseModel):
    center: tuple[float, float]
    radius: float = Field(ge=0, le=2000)


class FitRequest(BaseModel):
    points: list[tuple[float, float]] = Field(max_length=400)


@app.get("/api/health")
def health():
    return {"status": "healthy"}


@app.get("/api/grid")
def get_grid():
    return {
        "points": grid.points,
        "width": grid.width,
        "height": grid.height,
        "spacing": grid.spacing
    }


@app.post("/api/rasterize")
def rasterize(request: RasterRequest):
    selected = rasterizer.rasterize(
        request.center,
        request.radius
    )

    inner, outer = rasterizer.boundary_radii(
        request.center,
        selected
    )

    return {
        "selected": sorted(selected),
        "inner_radius": inner,
        "outer_radius": outer
    }


@app.post("/api/fit-circle")
def fit_circle(request: FitRequest):
    try:
        x, y, radius = circle_fitter.fit(request.points)

        return {
            "center": [x, y],
            "radius": radius
        }

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        ) from error


@app.post("/api/fit-ellipse")
def fit_ellipse(request: FitRequest):
    try:
        x, y, major, minor, angle = ellipse_fitter.fit(
            request.points
        )

        return {
            "center": [x, y],
            "semi_major": major,
            "semi_minor": minor,
            "angle": angle
        }

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        ) from error


static_dir = Path(__file__).resolve().parent / "static"

app.mount(
    "/",
    StaticFiles(directory=static_dir, html=True),
    name="frontend"
)
