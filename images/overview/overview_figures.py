"""Schematic of the computational setup for the wiki page Overview-in-Japanese.

The figure is a drawing, not a result: it reads no run. Dimensions are those of
the README (Steps 1-5: a 12 m x 12 m block against a wall; real tank: radius
13.716 m, molasses 14.88 m deep, wedge of 5 degrees).

Run from anywhere with the project environment:
    uv run python <wiki clone>/images/overview/overview_figures.py <wiki clone>/images/overview

The SVG is byte-for-byte reproducible with the same versions of matplotlib and
the Noto Sans CJK JP font.
"""

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch, Polygon, Rectangle, Wedge

INK, INK_2 = "#0b0b0b", "#52514e"
MOLASSES, MOLASSES_LATER = "#6b3f10", "#c79a5b"
AIR, GROUND, ACCENT = "#e8eef5", "#8c8a84", "#1f5fbf"
# Outline of the computed region: a white halo under a dark dashed line, so that
# it shows on the molasses and on the air alike.
HALO = (("white", 3.0, "-"), (INK, 1.1, "--"))

plt.rcParams.update({
    "font.family": "Noto Sans CJK JP",
    "font.size": 10,
    "axes.edgecolor": "#c3c2b7",
    "axes.labelcolor": INK_2,
    "xtick.color": INK_2,
    "ytick.color": INK_2,
    "svg.hashsalt": "overview-in-japanese",
})


def arrow(ax, start, end, color=ACCENT, width=1.6):
    """Draw a plain arrow from ``start`` to ``end`` in data coordinates."""
    ax.add_patch(FancyArrowPatch(start, end, arrowstyle="-|>", mutation_scale=12,
                                 color=color, linewidth=width))


def side_view(ax):
    """Initial state of Steps 1-5 seen from the side, true aspect ratio."""
    x_max, y_max = 48.0, 20.0
    ax.add_patch(Rectangle((0, 0), x_max, y_max, color=AIR, zorder=0))
    # Ground and wall, hatched outside the domain.
    ax.add_patch(Rectangle((-3, -2.2), x_max + 3, 2.2, facecolor="white",
                           edgecolor=GROUND, hatch="///", linewidth=0))
    ax.add_patch(Rectangle((-3, 0), 3, y_max, facecolor="white",
                           edgecolor=GROUND, hatch="///", linewidth=0))
    ax.plot([0, 0, x_max], [y_max, 0, 0], color=INK_2, linewidth=1.4)
    # The thin layer the column becomes (qualitative, dashed outline).
    xs = np.linspace(0, 44, 60)
    hs = 1.0 * (1 - (xs / 44) ** 6) ** (1 / 3)
    layer = np.column_stack([np.r_[xs, xs[::-1]], np.r_[hs, np.zeros_like(xs)]])
    ax.add_patch(Polygon(layer, closed=True, facecolor=MOLASSES_LATER,
                         edgecolor="none", alpha=0.9, zorder=2))
    # The column of molasses at t = 0.
    ax.add_patch(Rectangle((0, 0), 12, 12, facecolor=MOLASSES, edgecolor="none",
                           zorder=3))
    ax.text(6, 7.4, "液体 12 m × 12 m", color="white", ha="center", va="center",
            fontsize=10.5, zorder=4)
    ax.text(6, 4.6, "Step 4・5：糖蜜 10 °C\nStep 1〜3：水 20 °C", color="white",
            ha="center", va="center", fontsize=9, zorder=4, linespacing=1.4)
    ax.text(30, 16.2, "空気 4 °C", color=INK_2, ha="center", va="center")
    # Collapse.
    arrow(ax, (12.8, 9.0), (19.5, 4.2))
    ax.text(20.2, 6.6, "t = 0 で支えが一瞬で消え、\n重さで崩れる", color=INK, va="center",
            fontsize=9.5)
    ax.text(25.0, 2.2, "その後：薄く平たい層になって右へ広がる", color=INK, ha="center",
            va="center", fontsize=9.5)
    # Labels of the boundaries.
    ax.text(-1.5, 16.5, "壁", color=INK, ha="center", va="center", fontsize=9.5,
            bbox={"facecolor": "white", "edgecolor": "none", "pad": 1.5})
    ax.text(1.0, 17.0, "壁は左右対称の中心にあたる：\n幅 24 m の液柱の右半分だけを計算",
            color=INK_2, ha="left", va="center", fontsize=8.5, linespacing=1.35)
    ax.text(x_max / 2, -1.1, "地面：滑らない・熱を通さない", color=INK, ha="center",
            va="center", fontsize=9.5,
            bbox={"facecolor": "white", "edgecolor": "none", "pad": 1.5})
    ax.text(x_max - 0.5, 12.3, "右端は 180 m（Step 1〜4）\nまたは 400 m（Step 5）先。\n"
            "そこから外へ流れ出る", color=INK_2, ha="right", va="center", fontsize=8.5,
            linespacing=1.35)
    arrow(ax, (x_max - 5.0, 9.6), (x_max - 0.4, 9.6), color=INK_2, width=1.1)
    ax.set_xlim(-3, x_max)
    ax.set_ylim(-2.2, y_max)
    ax.set_aspect("equal")
    ax.set_xticks([0, 12, 24, 36, 48])
    ax.set_yticks([0, 12, 20])
    ax.set_xlabel("x [m]（途中まで）")
    ax.set_ylabel("高さ [m]")
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.set_title("(a) 横から見た計算の初期状態（Step 1〜5）", loc="left", fontsize=11,
                 color=INK)


def plane_view(ax):
    """Top view of the planar slice: the same in every section."""
    ax.add_patch(Rectangle((-38, -20), 76, 40, color=AIR, zorder=0))
    ax.add_patch(Rectangle((-12, -20), 24, 40, facecolor=MOLASSES, edgecolor="none",
                           zorder=2))
    for color, width, style in HALO:
        ax.add_patch(Rectangle((0, -0.8), 37, 1.6, facecolor="none", edgecolor=color,
                               linewidth=width, linestyle=style, zorder=3))
    for y in (-12, 12):
        arrow(ax, (13, y), (25, y))
        arrow(ax, (-13, y), (-25, y))
    ax.text(26, 3.0, "計算する断面\n（x = 0 から右へ）", color=INK, ha="center",
            va="bottom", fontsize=8.5, linespacing=1.3)
    ax.text(0, -6.0, "幅 24 m\n（Step 1〜5）", color="white", ha="center", va="center",
            fontsize=8.5, linespacing=1.3)
    ax.set_title("(b) 2 次元の断面（slice）", loc="left", fontsize=11, color=INK)
    caption(ax, "左右にだけ広がり、奥行き方向にはどこまでも同じ流れ。\n"
            "長い堤が一斉に崩れたのに近い")
    finish_top_view(ax, 38)


def radial_view(ax):
    """Top view of the axisymmetric wedge of the real tank."""
    radius = 13.716
    ax.add_patch(Rectangle((-38, -20), 76, 40, color=AIR, zorder=0))
    ax.add_patch(plt.Circle((0, 0), radius, facecolor=MOLASSES, edgecolor="none",
                            zorder=2))
    # The computed wedge, drawn wider than its 5 degrees so that it can be seen.
    for color, width, style in HALO:
        ax.add_patch(Wedge((0, 0), 37, -6, 6, facecolor="none", edgecolor=color,
                           linewidth=width, linestyle=style, zorder=3))
    for angle in np.deg2rad(np.arange(22.5, 360, 45)):
        c, s = np.cos(angle), np.sin(angle)
        arrow(ax, (14.5 * c, 14.5 * s), (19.5 * c, 19.5 * s))
    ax.text(27, 4.5, "計算する扇形\n（中心から外へ）", color=INK, ha="center", va="bottom",
            fontsize=8.5, linespacing=1.3)
    ax.text(0, -6.0, "半径 13.7 m\n深さ 14.9 m", color="white", ha="center",
            va="center", fontsize=8.5, linespacing=1.3)
    ax.set_title("(c) 円いタンクの軸対称（wedge）", loc="left", fontsize=11, color=INK)
    caption(ax, "四方へ広がる。半径が 2 倍になると面積は 4 倍になり、\n"
            "そのぶん早く薄くなる。扇形は実際は 5°（図では誇張）")
    finish_top_view(ax, 38)


def caption(ax, text):
    """Explanation under a top view."""
    ax.text(0.0, -0.04, text, color=INK_2, fontsize=8.5, va="top", linespacing=1.4,
            transform=ax.transAxes)


def finish_top_view(ax, half_width):
    """Common limits and frame of the top views."""
    ax.set_xlim(-half_width, half_width)
    ax.set_ylim(-20, 20)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)


def setup_figure(out):
    """Write ``setup.svg``: side view of Steps 1-5 and top views of slice and wedge."""
    fig = plt.figure(figsize=(10.0, 7.8))
    side = fig.add_axes([0.07, 0.50, 0.90, 0.45])
    plane = fig.add_axes([0.03, 0.10, 0.45, 0.30])
    radial = fig.add_axes([0.52, 0.10, 0.45, 0.30])
    side_view(side)
    plane_view(plane)
    radial_view(radial)
    fig.text(0.99, 0.005, "模式図（計算結果ではない）。寸法は README の設定から", color=INK_2,
             fontsize=7.5, ha="right", va="bottom")
    fig.savefig(out / "setup.svg", metadata={"Date": None})
    plt.close(fig)


def main():
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent
    out.mkdir(parents=True, exist_ok=True)
    setup_figure(out)


if __name__ == "__main__":
    main()
