"""Figures of the wiki page Air-under-the-molasses.

Run in the root of the main repository, where the cases are:
    uv run python <wiki clone>/images/air/air_figures.py <wiki clone>/images/air
"""

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap

sys.path.insert(0, ".")
from post.frames import load_case, load_frame

INK, INK_2 = "#0b0b0b", "#52514e"
CMAP = LinearSegmentedColormap.from_list("alpha", ["#ffffff", "#9cb9dc", "#4a2a0c"])
plt.rcParams.update({"font.size": 9, "axes.labelcolor": INK_2, "xtick.color": INK_2,
                     "ytick.color": INK_2, "axes.edgecolor": "#c3c2b7"})


def front(frame, depth):
    """Last column at least ``depth`` deep [m]."""
    return frame.grid.x[frame.depth() >= depth].max()


def save(fig, path):
    fig.savefig(path, dpi=150, metadata={"Software": None})
    plt.close(fig)


def toe(out):
    """Liquid fraction and velocity relative to the front at the toe."""
    case = load_case(Path("case-step5-central"))
    g = case.grid
    frames = {t: load_frame(case, t, temperature=False) for t in ("4", "5", "6")}
    speed = (front(frames["6"], 0.1) - front(frames["4"], 0.1)) / 2
    f, xf = frames["5"], front(frames["5"], 0.1)

    fig, (ax, ax2) = plt.subplots(2, 1, figsize=(8, 5.2), sharex=True, layout="constrained",
                                  height_ratios=[1.5, 1])
    im = ax.pcolormesh(g.x_faces - xf, g.y_faces, f.alpha, cmap=CMAP, vmin=0, vmax=1)
    ax.set(ylim=(0, 0.6), ylabel="height [m]")
    ax.set_title(f"Step 5, central, t = 5 s: velocity as seen from the front ({speed:.0f} m/s)",
                 loc="left", fontsize=9, color=INK)
    cols = [int(np.argmin(abs(g.x - xf - d))) for d in (-20, -16, -12, -8, -4, -1)]
    rows = [int(np.argmin(abs(g.y - y))) for y in (0.025, 0.125, 0.225, 0.325, 0.425)]
    for j in cols:
        for k in rows:
            if f.alpha[k, j] < 0.1:
                continue
            ax.annotate("", xytext=(g.x[j] - xf, g.y[k]),
                        xy=(g.x[j] - xf + (f.ux[k, j] - speed) * 0.2, g.y[k]),
                        arrowprops={"arrowstyle": "-|>", "color": "#f2a33a", "lw": 1.4,
                                    "shrinkA": 0, "shrinkB": 0, "mutation_scale": 8})
    fig.colorbar(im, ax=ax, label="liquid fraction", pad=0.01)

    d = g.x - xf
    keep = (d > -25) & (d <= 0)
    a, r = f.alpha[0], f.ux[0] / speed
    ax2.plot(d[keep], a[keep], color="#2a78d6", label="liquid fraction a₁")
    ax2.plot(d[keep], r[keep], color="#eb6834", ls="--", label="speed u₁ / U")
    ax2.plot(d[keep], ((1 - r) * (1 - a))[keep], color=INK, lw=2, label="(1 − u₁/U)(1 − a₁)")
    ax2.set(xlim=(-25, 2), ylim=(0, 1), xlabel="distance from the front [m]", ylabel="first cell")
    ax2.grid(color="#e1e0d9", lw=0.6)
    ax2.legend(frameon=False, ncol=3, loc="upper left", fontsize=8)
    save(fig, out / "toe.png")


def sheet(out):
    """Bottom 0.4 m of three tank slices at 20 s."""
    cases = [("case-tank-slice-central-dy50", "First cell 50 mm, no-slip"),
             ("case-tank-slice-central", "First cell 2 mm, no-slip"),
             ("case-exp6-tank-slice-wet4", "First cell 2 mm, α-dependent slip (n = 4)")]
    fig, axes = plt.subplots(3, 1, figsize=(8, 5.6), sharex=True, layout="constrained")
    for ax, (name, title) in zip(axes, cases):
        case = load_case(Path(name))
        g, f = case.grid, load_frame(case, "20", temperature=False)
        im = ax.pcolormesh(g.x_faces, g.y_faces, f.alpha, cmap=CMAP, vmin=0, vmax=1,
                           rasterized=True)
        xf = front(f, 0.1)
        ax.axvline(xf, color="#eb6834", ls="--", lw=1.2)
        right = xf > 350
        ax.annotate(f"0.1 m front {xf:.0f} m", (xf, 0.36), (-4 if right else 4, 0),
                    textcoords="offset points", ha="right" if right else "left", va="center",
                    fontsize=8, color=INK)
        ax.set(ylim=(0, 0.4), xlim=(150, 400), ylabel="height [m]")
        ax.set_title(title, loc="left", fontsize=9, color=INK)
    axes[-1].set_xlabel("x [m]")
    fig.colorbar(im, ax=axes, label="liquid fraction", pad=0.01)
    save(fig, out / "sheet.png")


if __name__ == "__main__":
    target = Path(sys.argv[1])
    toe(target)
    sheet(target)
