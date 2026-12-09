"""One look for every figure: colours, ink, fonts and sizes.

The colours are the validated categorical palette from the dataviz method (light mode,
first slots in fixed order). Slots 1 to 3 pass every colour vision check as a set, so
up to three series can sit side by side in any chart. Text always uses the ink colours,
never a series colour.
"""

import matplotlib as mpl

SERIES = ("#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647")
"""Categorical colours in fixed order: blue, orange, aqua, yellow, magenta, green, violet, red."""

BLUE_RAMP = ("#cce3fd", "#9dc8f7", "#6aabf1", "#338ced", "#2370cd", "#1757ac", "#0e3d7e")
"""One hue, light to dark, for magnitude (sequential)."""

INK = "#191919"
"""Primary text and outlines."""

INK_SOFT = "#666666"
"""Secondary text: axis titles, ticks, notes."""

GRID = "#e7e7e7"
"""Hairline gridlines."""

AXIS = "#c2c2c2"
"""Baselines and axes."""

MUTED = "#b5b5b5"
"""Parts of a drawing that are context, not the point (springs in a mode plot)."""

SURFACE = "#ffffff"
"""Figure background."""

WIDTH = 10.0
"""Default figure width in inches, fits an A4 page and a 16:9 slide."""

DPI = 200
"""Resolution of saved PNG files."""


def apply() -> None:
    """Set matplotlib defaults so every figure shares the same look."""
    mpl.rcParams.update(
        {
            "figure.facecolor": SURFACE,
            "axes.facecolor": SURFACE,
            "savefig.facecolor": SURFACE,
            "font.family": "sans-serif",
            "font.size": 12,
            "text.color": INK,
            "axes.labelcolor": INK_SOFT,
            "axes.edgecolor": AXIS,
            "axes.linewidth": 1.0,
            "axes.grid": False,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.titlesize": 13,
            "axes.titleweight": "bold",
            "axes.titlecolor": INK,
            "xtick.color": INK_SOFT,
            "ytick.color": INK_SOFT,
            "grid.color": GRID,
            "grid.linewidth": 0.8,
            "legend.frameon": False,
            "lines.linewidth": 2.0,
            "mathtext.fontset": "dejavusans",
            "savefig.dpi": DPI,
            "savefig.bbox": "tight",
            "savefig.pad_inches": 0.15,
        }
    )
