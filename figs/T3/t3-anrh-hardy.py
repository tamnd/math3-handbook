"""T3, Chapter 12, fig:anrh-hardy. The function Z(t) for 100 <= t <= 120 with its areas above and below the axis.

The program checks the areas 22.615 and 8.924 by Simpson's rule between the zeros."""

import numpy as np

from _anrh import hardy
from _anzf import zeros
from mhb.figlib import FULL, figure

A, B = 100.0, 120.0
G = [A] + [float(g) for g in zeros(A, B, 0.02)] + [B]
UP = DOWN = 0.0
PARTS = []
for a, b in zip(G[:-1], G[1:]):
    t = np.linspace(a, b, 61)
    z = hardy(t)
    area = (b - a) / 180 * (z[0] + 4 * z[1::2].sum() + 2 * z[2:-1:2].sum() + z[-1])
    UP, DOWN = UP + max(area, 0), DOWN + max(-area, 0)
    PARTS.append((list(zip(t[::3], z[::3])), area))
assert abs(UP - 22.615) < 6e-4 and abs(DOWN - 8.924) < 6e-4
T = np.linspace(A, B, 500)
Z = hardy(T)
ALT = ("The graph of Z(t) for t from 100 to 120 crosses the horizontal axis at every zero. The hills above the axis have a light colour, "
       "the valleys below have a grey tint. On the whole, the hills are higher and wider than the valleys.")


@figure("t3-anrh-hardy", size=(FULL, 2.6), aspect="auto", alt=ALT)
def hardy_figure(c):
    lo, hi = float(Z.min()), float(Z.max())
    for pts, area in PARTS:
        c.region([(pts[0][0], 0)] + pts + [(pts[-1][0], 0)], color="series1" if area > 0 else "muted", k=0.75)
    c.axes(A, B, np.floor(lo), np.ceil(hi), xlabel="", ylabel="Z(t)", xticks=[100, 105, 110, 115, 120], yticks=[-2, 2, 4, 6],
           origin=(A, 0), over=0.4, zero="", bare=("x100", "x105", "x110", "x115", "x120"))
    c.label((B + 0.4, 0), "t", pos="right", gap=2)   # past the arrow, so that it stays clear of the last tick
    for x in (100, 105, 110, 115, 120):
        c.label((x, np.floor(lo)), str(x), pos="below", size="footnotesize")
    c.curve(list(zip(T, Z)), color="series1", width=1.2)
