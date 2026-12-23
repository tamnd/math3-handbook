"""G8, Chapter 9, fig:rtop-critical.

The cell [0, 1]^2 of the square torus with p at its corners. (a) The critical points (1/2, 0) and (1/2, 1/2) with their shortest geodesics to p and
the initial vectors of these. (b) The same for the regular points (1/2, 0.3) and (0.3, 0.7), with a line that has all vectors on one side.
The program finds the shortest geodesics among 25 lattice points and checks with 720 directions which points are critical.
"""

import math

import numpy as np

from mhb.figlib import figure
from mhb.figlib.tikz import tint

LATTICE = [np.array([i, j], float) for i in range(-2, 3) for j in range(-2, 3)]


def ways(x):
    d = min(np.linalg.norm(m - x) for m in LATTICE)
    return [m for m in LATTICE if np.linalg.norm(m - x) < d + 1e-9]


def critical(x):
    U = [(m - x) / np.linalg.norm(m - x) for m in ways(x)]
    return all(max(u @ (math.cos(t), math.sin(t)) for u in U) >= -1e-9 for t in np.linspace(0, 2 * math.pi, 720))


A = [np.array([0.5, 0.0]), np.array([0.5, 0.5])]
B = [np.array([0.5, 0.3]), np.array([0.3, 0.7])]
assert all(critical(x) for x in A) and not any(critical(x) for x in B)
assert [len(ways(x)) for x in A + B] == [2, 4, 2, 1]
ALT = ("Two squares with p at each corner. On the left the middle point has four arrows to the corners, and the middle of the lower side has two "
       "opposite arrows. On the right a point with two arrows down to the left and right, and a point with one arrow, each with a dashed line.")


@figure("g8-rtop-critical", size=(4.8, 2.3), panels=2, share=True, alt=ALT)
def picture(a, b):
    sq = [(0, 0), (1, 0), (1, 1), (0, 1)]
    for ax, pts in ((a, A), (b, B)):
        ax.path(sq, color=None, closed=True, fill=tint("light", 0.5))
        ax.path(sq, color="muted", width=0.9, closed=True)
        for i, x in enumerate(pts):
            col = ("series1", "series2")[i]
            for m in ways(x):
                ax.path([x, m], color=col, width=0.7)
            for m in ways(x):
                ax.arrow(x, x + 0.2 * (m - x) / np.linalg.norm(m - x), color=col, width=1.7)
            ax.point(x, r=1.8)
            if ax is b:
                s = sum((m - x) / np.linalg.norm(m - x) for m in ways(x))
                n = 0.22 * np.array([-s[1], s[0]]) / np.linalg.norm(s)
                ax.path([x - n, x + n], color="ink", width=0.8, dash="dashed")
        for x, y in sq:
            ax.point((x, y), "p", pos=("above" if y else "below") + (" right" if x else " left"), r=1.7)
