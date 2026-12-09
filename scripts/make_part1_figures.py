"""Make every Part 1 figure (and the intro figure) into `figures/`.

Run: `uv run scripts/make_part1_figures.py`

Every number drawn here comes from the `sss` engine, nothing is typed in by hand.
File names match the placeholder IDs in `report/` and `slides/`.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation, PillowWriter

from sss import chain, fixed_dofs, modes, solve_static, spring_energies
from sss.viz import draw_force, draw_matrix, draw_node, draw_spring, draw_wall, style
from sss.viz.style import AXIS, BLUE_RAMP, GRID, INK, INK_SOFT, MUTED, SERIES

OUT = Path(__file__).resolve().parents[1] / "figures"

K_KN = np.array([1.0, 2.0, 3.0])
"""Spring stiffnesses of the Part 1 chain, in kN/m."""

PULL = 6.0
"""The Part 1 pull at node 3, in newtons."""

SPRING_COLORS = SERIES[:3]


def setup():
    """The Part 1 chain in SI units, held at node 0, with the 6 N pull solved."""
    system = chain(K_KN * 1000.0)
    held = fixed_dofs(system, [0])
    result = solve_static(system, [0.0, 0.0, 0.0, PULL], held)
    return system, held, result


def canvas(width: float = style.WIDTH, height: float = 3.0):
    fig, ax = plt.subplots(figsize=(width, height))
    ax.set_aspect("equal")
    ax.axis("off")
    return fig, ax


def save(fig, name: str) -> None:
    fig.savefig(OUT / f"{name}.png")
    plt.close(fig)
    print(f"wrote figures/{name}.png")


def draw_chain(
    ax, xs, y: float = 0.0, colors=SPRING_COLORS, labels: bool = True, coils: int = 6
) -> None:
    """Wall, three springs and four nodes, nodes at positions `xs`."""
    draw_wall(ax, xs[0], y - 0.35, y + 0.35)
    for s in range(3):
        draw_spring(ax, (xs[s], y), (xs[s + 1], y), color=colors[s], coils=coils)
    for i, x in enumerate(xs):
        draw_node(ax, (x, y), label=f"node {i}" if labels and i else None)
    if labels:
        ax.text(xs[0] + 0.12, y - 0.22, "node 0", ha="left", va="top", fontsize=11, color=INK_SOFT)


def fig_structure_as_springs() -> None:
    """A small truss drawn with solid bars, and the same truss as nodes and springs."""
    bottom = [(x, 0.0) for x in range(5)]
    top = [(x, 1.0) for x in range(1, 4)]
    nodes = bottom + top
    bars = [
        (0, 1),
        (1, 2),
        (2, 3),
        (3, 4),
        (5, 6),
        (6, 7),
        (0, 5),
        (5, 1),
        (5, 2),
        (6, 2),
        (7, 2),
        (7, 3),
        (7, 4),
    ]
    fig, axes = plt.subplots(1, 2, figsize=(style.WIDTH, 2.8))
    for ax, title in zip(axes, ("A truss bridge", "The same bridge as springs"), strict=True):
        ax.set_aspect("equal")
        ax.axis("off")
        ax.set_title(title, pad=12)
        ax.set_xlim(-0.5, 4.5)
        ax.set_ylim(-0.6, 1.4)
        for x in (0, 4):
            ax.add_patch(
                plt.Polygon([(x, 0), (x - 0.18, -0.3), (x + 0.18, -0.3)], color=INK_SOFT, lw=0)
            )
    for i, j in bars:
        (x0, y0), (x1, y1) = nodes[i], nodes[j]
        axes[0].plot([x0, x1], [y0, y1], color=INK_SOFT, lw=5, solid_capstyle="round")
        draw_spring(axes[1], nodes[i], nodes[j], color=SERIES[0], coils=5, width=0.07, lw=1.6)
    for p in nodes:
        axes[0].plot(*p, "o", ms=7, color=INK)
        draw_node(axes[1], p, size=8)
    fig.text(0.5, 0.48, "model  →", ha="center", va="center", fontsize=13, color=INK_SOFT)
    save(fig, "p0-structure-as-springs")


def fig_hooke() -> None:
    """A spring at rest and stretched, next to the force against stretch line."""
    fig = plt.figure(figsize=(style.WIDTH, 3.4))
    left = fig.add_axes((0.0, 0.05, 0.52, 0.9))
    left.set_aspect("equal")
    left.axis("off")
    for y, end, label in ((0.8, 2.0, "at rest"), (-0.4, 2.7, "pulled")):
        draw_wall(left, 0.0, y - 0.3, y + 0.3)
        draw_spring(left, (0.0, y), (end, y), color=SERIES[0], coils=7)
        draw_node(left, (end, y))
        left.text(-0.25, y, label, ha="right", va="center", color=INK_SOFT)
    draw_force(left, (2.7, -0.4), (0.7, 0.0), label="F")
    left.plot([2.0, 2.0], [0.55, -0.75], color=AXIS, lw=1, ls="--")
    left.annotate(
        "",
        xy=(2.7, -0.85),
        xytext=(2.0, -0.85),
        arrowprops={"arrowstyle": "<->", "color": INK_SOFT},
    )
    left.text(2.35, -1.0, "x", ha="center", va="top", color=INK)
    left.set_xlim(-1.3, 4.0)
    left.set_ylim(-1.3, 1.3)

    right = fig.add_axes((0.6, 0.18, 0.37, 0.72))
    x = np.linspace(0, 1, 50)
    right.plot(x, x, color=SERIES[0], lw=2.4)
    right.fill_between(x, 0, x, color=SERIES[0], alpha=0.15, lw=0)
    right.text(0.62, 0.22, r"$E = \frac{1}{2} k x^2$", fontsize=14, color=INK)
    right.text(0.35, 0.62, r"slope $k$", fontsize=12, color=INK_SOFT, rotation=0)
    right.set_xlabel("stretch x")
    right.set_ylabel("force F")
    right.set_xticks([])
    right.set_yticks([])
    right.set_xlim(0, 1.05)
    right.set_ylim(0, 1.05)
    right.set_title("Hooke's law: F = k x", loc="left")
    save(fig, "p1-hooke")


def fig_chain_setup() -> None:
    """The Part 1 example: wall, springs of 1, 2 and 3 kN/m, a 6 N pull at node 3."""
    fig, ax = canvas(height=2.4)
    xs = [0.0, 2.0, 4.0, 6.0]
    draw_chain(ax, xs)
    for s, k in enumerate(K_KN):
        ax.text(
            (xs[s] + xs[s + 1]) / 2,
            0.32,
            f"k = {k:g} kN/m",
            ha="center",
            va="bottom",
            fontsize=12,
            color=INK,
        )
    draw_force(ax, (6.0, 0.0), (1.0, 0.0), label=f"{PULL:g} N")
    ax.set_xlim(-0.6, 8.0)
    ax.set_ylim(-0.7, 0.8)
    save(fig, "p1-chain-setup")


def fig_assembly() -> None:
    """Three spring blocks in their 4 by 4 places, adding up to K."""
    system, _, _ = setup()
    k_full = system.stiffness_matrix.toarray() / 1000.0
    fig, ax = canvas(height=2.6)
    cell, gap = 0.42, 0.75
    width = 4 * cell
    total = np.zeros((4, 4))
    owners: list[list[list[str]]] = [[[] for _ in range(4)] for _ in range(4)]
    x = 0.0
    for s, k in enumerate(K_KN):
        block = np.zeros((4, 4))
        block[s : s + 2, s : s + 2] = k * np.array([[1, -1], [-1, 1]])
        total += block
        colors = [[[SPRING_COLORS[s]] if block[i, j] else [] for j in range(4)] for i in range(4)]
        for i in range(4):
            for j in range(4):
                if block[i, j]:
                    owners[i][j].append(SPRING_COLORS[s])
        draw_matrix(ax, block, (x, 0.0), cell=cell, colors=colors)
        ax.text(
            x + width / 2,
            -0.3,
            f"spring {s} to {s + 1}",
            ha="center",
            va="top",
            fontsize=11,
            color=INK_SOFT,
        )
        x += width
        ax.text(
            x + gap / 2,
            2 * cell,
            "+" if s < 2 else "=",
            ha="center",
            va="center",
            fontsize=20,
            color=INK,
        )
        x += gap
    assert np.allclose(total, k_full)
    draw_matrix(ax, total, (x, 0.0), cell=cell, colors=owners)
    ax.text(
        x + width / 2,
        -0.3,
        "K  (kN/m)",
        ha="center",
        va="top",
        fontsize=11,
        color=INK,
        fontweight="bold",
    )
    ax.set_xlim(-0.3, x + width + 0.3)
    ax.set_ylim(-0.7, 4 * cell + 0.2)
    save(fig, "p1-assembly")


def fig_displacements() -> None:
    """The chain at rest and after the 6 N pull, motions exaggerated."""
    _, _, result = setup()
    u_mm = result.displacements[:, 0] * 1000.0
    scale = 0.08  # drawing units per mm, so 11 mm shows clearly
    rest = np.array([0.0, 2.0, 4.0, 6.0])
    moved = rest + scale * u_mm
    fig, ax = canvas(height=3.2)
    draw_chain(ax, rest, y=1.0, labels=False)
    draw_chain(ax, moved, y=-0.4, labels=False)
    ax.text(-0.5, 1.0, "at rest", ha="right", va="center", color=INK_SOFT)
    ax.text(-0.5, -0.4, "pulled", ha="right", va="center", color=INK_SOFT)
    for i in range(4):
        ax.plot([rest[i], rest[i]], [0.75, -0.65], color=AXIS, lw=1, ls="--", zorder=0)
        ax.text(
            moved[i] + (0.12 if i == 0 else 0.0),
            -0.75,
            f"+{u_mm[i]:.0f} mm" if i else "0 mm",
            ha="left" if i == 0 else "center",
            va="top",
            fontsize=11,
            color=INK,
        )
    draw_force(ax, (moved[-1], -0.4), (0.9, 0.0), label=f"{PULL:g} N")
    ax.text(
        moved[-1] + 1.4,
        1.0,
        "motion drawn\n80 times bigger",
        ha="left",
        va="center",
        fontsize=10,
        color=INK_SOFT,
    )
    ax.set_xlim(-1.6, 9.2)
    ax.set_ylim(-1.2, 1.5)
    save(fig, "p1-displacements")


def fig_interlacing() -> None:
    """Eigenvalues of the free chain and the chain held at node 0, on two number lines."""
    system = chain(K_KN)
    free = modes(system).values
    held = modes(system, fixed_dofs(system, [0])).values
    fig, ax = plt.subplots(figsize=(style.WIDTH, 2.4))
    rows = (("free chain", free, 1.0, SERIES[0]), ("left end held", held, 0.0, SERIES[1]))
    for label, values, y, color in rows:
        ax.axhline(y, color=AXIS, lw=1, zorder=0)
        ax.plot(
            values, np.full_like(values, y), "o", ms=11, color=color, mec="white", mew=2, zorder=3
        )
        for v in values:
            ax.text(
                v, y + 0.2, f"{max(v, 0):.3f}", ha="center", va="bottom", fontsize=10, color=INK
            )
        ax.text(-0.35, y, label, ha="right", va="center", fontsize=11, color=INK)
    for v in free:
        ax.plot([v, v], [-0.25, 1.0], color=GRID, lw=1.2, zorder=0)
    ax.set_xlim(-0.2, 8.3)
    ax.set_ylim(-0.6, 1.6)
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.set_xlabel("eigenvalue (kN/m)")
    ax.set_title("Each held eigenvalue sits between two free ones", loc="left")
    save(fig, "p1-interlacing")


def fig_modes() -> None:
    """The three modes of the held chain, as arrows on the nodes."""
    system = chain(K_KN)
    result = modes(system, fixed_dofs(system, [0]))
    xs = np.array([0.0, 2.0, 4.0, 6.0])
    fig, axes = plt.subplots(3, 1, figsize=(style.WIDTH, 3.9))
    for row, (ax, value, shape) in enumerate(
        zip(axes, result.values, result.shapes[:, :, 0], strict=True)
    ):
        ax.set_aspect("equal")
        ax.axis("off")
        draw_chain(ax, xs, colors=(MUTED,) * 3, labels=False)
        for i in range(1, 4):
            if abs(shape[i]) > 1e-9:
                draw_force(ax, (xs[i], 0.0), (1.0 * shape[i], 0.0), color=SERIES[0])
            ax.text(
                xs[i],
                -0.3,
                f"{shape[i]:+.2f}".replace("+0.00", "0").replace("-0.00", "0"),
                ha="center",
                va="top",
                fontsize=10,
                color=INK_SOFT,
            )
        name = ("softest", "", "stiffest")[row]
        title = f"mode {row + 1}" + (f" ({name})" if name else "")
        ax.text(
            -1.0,
            0.0,
            f"{title}\nλ = {value:.3f} kN/m",
            ha="right",
            va="center",
            fontsize=11,
            color=INK,
        )
        ax.set_xlim(-4.0, 8.0)
        ax.set_ylim(-0.6, 0.5)
    save(fig, "p1-modes")


def anim_modes() -> None:
    """The held chain vibrating in each mode, speed set by the square root of λ (rounded)."""
    system = chain(K_KN)
    result = modes(system, fixed_dofs(system, [0]))
    rest = np.array([0.0, 2.0, 4.0, 6.0])
    # True speeds are sqrt(λ / λ1) = 1, 3.41, 5.48. Rounded to whole numbers so the GIF
    # loops without a jump. The order (softest slowest) stays true.
    frequencies = np.round(np.sqrt(result.values / result.values[0]))
    fig, axes = plt.subplots(3, 1, figsize=(8.0, 4.2))
    lines = []
    for row, ax in enumerate(axes):
        ax.set_aspect("equal")
        ax.axis("off")
        ax.set_xlim(-3.2, 7.6)
        ax.set_ylim(-0.45, 0.45)
        ax.text(
            -0.6,
            0,
            f"mode {row + 1}\nλ = {result.values[row]:.3f}",
            ha="right",
            va="center",
            fontsize=10,
        )
        draw_wall(ax, 0.0)
        lines.append(ax)
    frames = 90

    def update(frame: int):
        t = 2 * np.pi * frame / frames
        for row, ax in enumerate(lines):
            for artist in ax.lines[8:] + ax.patches:
                artist.remove()
            xs = rest + 0.9 * result.shapes[row, :, 0] * np.sin(frequencies[row] * t)
            for s in range(3):
                draw_spring(ax, (xs[s], 0), (xs[s + 1], 0), color=SPRING_COLORS[s])
            for x in xs:
                draw_node(ax, (x, 0))
        return []

    animation = FuncAnimation(fig, update, frames=frames, interval=50)
    animation.save(OUT / "p1-modes-animated.gif", writer=PillowWriter(fps=20), dpi=110)
    plt.close(fig)
    print("wrote figures/p1-modes-animated.gif")


def fig_energy_compare() -> None:
    """Energy for four load cases, each bar split by spring."""
    system = chain(K_KN * 1000.0)
    held = fixed_dofs(system, [0])
    cases = (
        ("6 N at node 3", [0, 0, 0, 6.0]),
        ("6 N at node 1", [0, 6.0, 0, 0]),
        ("2 N at nodes 1, 2, 3", [0, 2.0, 2.0, 2.0]),
        ("12 N at node 3", [0, 0, 0, 12.0]),
    )
    energies = np.array(
        [
            spring_energies(system, solve_static(system, f, held).displacements) * 1000
            for _, f in cases
        ]
    )
    fig, ax = plt.subplots(figsize=(style.WIDTH, 3.6))
    ys = np.arange(len(cases))[::-1]
    left = np.zeros(len(cases))
    for s in range(3):
        ax.barh(
            ys,
            energies[:, s],
            left=left,
            height=0.55,
            color=SPRING_COLORS[s],
            edgecolor="white",
            linewidth=2,
            label=f"spring {s} to {s + 1} (k = {K_KN[s]:g} kN/m)",
        )
        left += energies[:, s]
    for y, total in zip(ys, left, strict=True):
        ax.text(total + 2, y, f"{total:.1f} mJ", va="center", fontsize=11, color=INK)
    ax.set_yticks(ys, [name for name, _ in cases])
    ax.tick_params(axis="y", length=0, labelcolor=INK)
    ax.set_xlabel("stored energy (mJ)")
    ax.set_xlim(0, left.max() * 1.15)
    ax.xaxis.grid(True)
    ax.set_axisbelow(True)
    ax.spines["left"].set_visible(False)
    ax.legend(loc="upper right", fontsize=10)
    ax.set_title("Same chain, different loads", loc="left")
    save(fig, "p1-energy-compare")


def fig_energy_bowl() -> None:
    """Energy over two motions: a bowl (stable) and a flat valley (unstable)."""
    a, b = np.meshgrid(np.linspace(-1, 1, 60), np.linspace(-1, 1, 60))
    fig = plt.figure(figsize=(style.WIDTH, 4.2))
    surfaces = (
        ("Stable: every eigenvalue positive", 0.5 * (1.0 * a**2 + 2.0 * b**2), None),
        ("Unstable: one eigenvalue is zero", 0.5 * (2.0 * a**2), (0.0, 0.6)),
    )
    for index, (title, energy, ball) in enumerate(surfaces):
        ax = fig.add_subplot(1, 2, index + 1, projection="3d", computed_zorder=False)
        ax.plot_surface(
            a,
            b,
            energy,
            cmap=matplotlib.colors.LinearSegmentedColormap.from_list("blue", BLUE_RAMP),
            zorder=1,
            linewidth=0,
            antialiased=True,
            alpha=0.9,
            rstride=2,
            cstride=2,
        )
        if ball is None:
            ax.scatter([0], [0], [0.02], s=90, color=SERIES[1], depthshade=False, zorder=5)
        else:
            ax.plot([0, 0], [-1, 1], [0.01, 0.01], color=SERIES[1], lw=2, ls="--", zorder=4)
            ax.scatter(
                [ball[0]], [ball[1]], [0.03], s=90, color=SERIES[1], depthshade=False, zorder=5
            )
        ax.set_title(title, fontsize=12, pad=0)
        ax.set_xlabel("motion 1", labelpad=-8)
        ax.set_ylabel("motion 2", labelpad=-8)
        ax.set_zlabel("energy", labelpad=-8)
        ax.set_xticks([])
        ax.set_yticks([])
        ax.set_zticks([])
        ax.view_init(elev=28, azim=-60)
    save(fig, "p1-energy-bowl")


def main() -> None:
    style.apply()
    OUT.mkdir(exist_ok=True)
    fig_structure_as_springs()
    fig_hooke()
    fig_chain_setup()
    fig_assembly()
    fig_displacements()
    fig_interlacing()
    fig_modes()
    anim_modes()
    fig_energy_compare()
    fig_energy_bowl()


if __name__ == "__main__":
    main()
