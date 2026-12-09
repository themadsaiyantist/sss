"""Small drawing helpers shared by all figures: springs, walls, nodes, forces, matrices."""

from collections.abc import Sequence

import numpy as np
from matplotlib.axes import Axes
from matplotlib.patches import FancyArrowPatch, Polygon, Rectangle
from numpy.typing import ArrayLike, NDArray

from sss.viz.style import GRID, INK, INK_SOFT, SURFACE


def spring_path(
    start: ArrayLike, end: ArrayLike, coils: int = 6, width: float = 0.12, lead: float = 0.18
) -> NDArray[np.float64]:
    """Points of a zigzag spring from `start` to `end`, shape (n, 2).

    The zigzag keeps the same number of coils whatever the length, so a stretched
    spring looks stretched. `lead` is the straight part at each end, as a fraction.
    """
    p0, p1 = np.asarray(start, dtype=float), np.asarray(end, dtype=float)
    axis = p1 - p0
    length = float(np.linalg.norm(axis))
    along = axis / length
    across = np.array([-along[1], along[0]])
    ts = np.concatenate(
        [[0.0, lead], np.linspace(lead, 1 - lead, 2 * coils + 1)[1:-1], [1 - lead, 1.0]]
    )
    offsets = np.zeros_like(ts)
    offsets[2:-2] = width * np.where(np.arange(ts.size - 4) % 2 == 0, 1.0, -1.0)
    return p0 + np.outer(ts * length, along) + np.outer(offsets, across)


def draw_spring(ax: Axes, start: ArrayLike, end: ArrayLike, color: str = INK, **kwargs) -> None:
    """Draw one zigzag spring."""
    path = spring_path(
        start, end, **{k: kwargs.pop(k) for k in ("coils", "width", "lead") if k in kwargs}
    )
    ax.plot(path[:, 0], path[:, 1], color=color, solid_joinstyle="round", **{"lw": 2.2, **kwargs})


def draw_wall(ax: Axes, x: float, y0: float = -0.35, y1: float = 0.35, side: str = "left") -> None:
    """A vertical wall with hatch marks on its back side."""
    ax.plot([x, x], [y0, y1], color=INK, lw=2.5, solid_capstyle="butt")
    sign = -1 if side == "left" else 1
    for y in np.linspace(y0 + 0.05, y1, 7):
        ax.plot([x, x + sign * 0.08], [y, y - 0.08], color=INK_SOFT, lw=1.2)


def draw_node(
    ax: Axes, point: ArrayLike, label: str | None = None, color: str = INK, size: float = 9.0
) -> None:
    """A node as a filled dot with a white ring, and an optional label under it."""
    x, y = np.asarray(point, dtype=float)
    ax.plot(x, y, "o", ms=size, color=color, mec=SURFACE, mew=2, zorder=5)
    if label is not None:
        ax.text(x, y - 0.22, label, ha="center", va="top", fontsize=11, color=INK_SOFT)


def draw_force(
    ax: Axes, point: ArrayLike, vector: ArrayLike, label: str | None = None, color: str = INK
) -> None:
    """An arrow from `point` along `vector`, with an optional label at its tip."""
    p = np.asarray(point, dtype=float)
    v = np.asarray(vector, dtype=float)
    ax.add_patch(
        FancyArrowPatch(
            p, p + v, arrowstyle="-|>", mutation_scale=18, lw=2.2, color=color, zorder=6
        )
    )
    if label is not None:
        tip = p + v
        ax.text(
            tip[0] + 0.06 * np.sign(v[0] or 1), tip[1], label, va="center", fontsize=12, color=INK
        )


def draw_matrix(
    ax: Axes,
    values: NDArray[np.float64],
    origin: tuple[float, float],
    cell: float = 0.5,
    colors: Sequence[Sequence[Sequence[str]]] | None = None,
    fmt: str = "{:g}",
) -> None:
    """Draw a matrix as a grid of cells with numbers.

    Args:
        values: the matrix entries.
        origin: bottom left corner of the grid.
        cell: side length of one cell.
        colors: per cell, a list of fill colours. One colour fills the cell, two split it
            along the diagonal, none leaves it blank.
        fmt: format for the numbers. Zero cells stay empty.
    """
    rows, cols = values.shape
    x0, y0 = origin
    for i in range(rows):
        for j in range(cols):
            x, y = x0 + j * cell, y0 + (rows - 1 - i) * cell
            fills = list(colors[i][j]) if colors is not None else []
            if len(fills) == 1:
                ax.add_patch(Rectangle((x, y), cell, cell, color=fills[0], alpha=0.85, lw=0))
            elif len(fills) >= 2:
                ax.add_patch(
                    Polygon(
                        [(x, y + cell), (x + cell, y + cell), (x, y)],
                        color=fills[0],
                        alpha=0.85,
                        lw=0,
                    )
                )
                ax.add_patch(
                    Polygon(
                        [(x + cell, y + cell), (x + cell, y), (x, y)],
                        color=fills[1],
                        alpha=0.85,
                        lw=0,
                    )
                )
            ax.add_patch(
                Rectangle(
                    (x, y), cell, cell, fill=False, edgecolor=GRID if not fills else SURFACE, lw=1.5
                )
            )
            if values[i, j] != 0:
                text_color = SURFACE if fills else INK
                ax.text(
                    x + cell / 2,
                    y + cell / 2,
                    fmt.format(values[i, j]),
                    ha="center",
                    va="center",
                    fontsize=11,
                    color=text_color,
                    fontweight="bold" if fills else "normal",
                )
    # Square brackets just outside the grid, ticks pointing inward.
    top, bottom = y0 + rows * cell + 0.04, y0 - 0.04
    for edge, inward in ((x0 - 0.06, 1.0), (x0 + cols * cell + 0.06, -1.0)):
        tick = edge + inward * 0.12
        ax.plot([tick, edge, edge, tick], [bottom, bottom, top, top], color=INK, lw=1.6)
