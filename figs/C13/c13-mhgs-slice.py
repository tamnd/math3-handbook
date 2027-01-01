"""C13, Chapter 7, fig:mhgs-slice. One step of the slice sampler for the density with two modes
f(x) = exp(-2 (x + 1.5)^2) + 0.8 exp(-(x - 1.3)^2) on [-3.5, 3.5], not normalized. The current point is x = -1.3, the
level is u = 0.45 f(x), and the new point x' = 1.6 is a point of the slice. The slice S(u) = {f > u} is computed by
bisection on a fine grid. Checked: S(u) has exactly two pieces, x lies in the left one and x' in the right one, and
u < f(x)."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import WIDE, figure, style  # noqa: E402

import math  # noqa: E402

import numpy as np  # noqa: E402


def f(x):
    return np.exp(-2 * (x + 1.5) ** 2) + 0.8 * np.exp(-(x - 1.3) ** 2)


X0, X1 = -3.5, 3.5
X = -1.3
FX = float(f(X))
U = 0.45 * FX
XNEW = 1.6


def bisect(a, b):
    """A point where f - U changes sign in [a, b]."""
    ga = f(a) - U
    for _ in range(60):
        m = (a + b) / 2
        if (f(m) - U) * ga > 0:
            a, ga = m, f(m) - U
        else:
            b = m
    return (a + b) / 2


GRID = np.linspace(X0, X1, 7001)
INSIDE = f(GRID) > U
EDGES = [bisect(GRID[k], GRID[k + 1]) for k in range(len(GRID) - 1) if INSIDE[k] != INSIDE[k + 1]]
assert not INSIDE[0] and not INSIDE[-1] and len(EDGES) == 4
PIECES = [(EDGES[0], EDGES[1]), (EDGES[2], EDGES[3])]
assert PIECES[0][0] < X < PIECES[0][1] and PIECES[1][0] < XNEW < PIECES[1][1] and 0 < U < FX
YMAX = 1.1

ALT = ("A curve with two humps over the x axis, a taller narrow one on the left and a lower wide one on the right. A "
       f"vertical dashed segment rises from the current point x = {X} on the axis to the curve, with a dot at the "
       f"height u = {U:.2f}. A horizontal dotted line at the height u cuts both humps. Two thick segments on the axis "
       f"mark the slice, from {PIECES[0][0]:.2f} to {PIECES[0][1]:.2f} and from {PIECES[1][0]:.2f} to "
       f"{PIECES[1][1]:.2f}. A dot on the axis marks the new point x' = {XNEW} in the right piece.")


@figure("c13-mhgs-slice", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def draw(cv):
    cv.axes(X0, X1, 0, YMAX, xlabel="x", ylabel="", xticks=[X, XNEW], xticklabels=["x", "x'"], yticks=[U, FX],
            yticklabels=["u", "f(x)"], origin=(X0, 0), over=0.2)
    cv.function(f, X0, X1, n=400, color="series1", width=style.CURVE)
    cv.segment((X, 0), (X, FX), color="muted", width=style.CTRL, dash="dashed")
    cv.segment((X0, U), (X1, U), color="muted", width=style.CTRL, dash="dotted")
    for a, b in PIECES:
        cv.segment((a, 0), (b, 0), color="series2", width=2.4)
    cv.point((X, U), r=1.6)
    cv.point((XNEW, 0), r=1.8, color="series2")
