"""C8, Chapter 5, fig:symn-cyclic. A motion in the central field U = r^2/2, m = 1, in two charts.

The motion is x = (1.5 cos t, 0.7 sin t) with the angular momentum 1.05, which the program asserts at all points from
r and theta. (a) The plane, with the positions at the times j pi/8. (b) The polar chart over one turn, and the same
curve shifted by 0.8 in theta.
"""

import math

import numpy as np
from symnkit import points

from mhb.figlib import figure, style

TS = np.linspace(0, 2 * math.pi, 401)
P = np.column_stack([1.5 * np.cos(TS), 0.7 * np.sin(TS)])
R = np.hypot(P[:, 0], P[:, 1])
TH = np.unwrap(np.arctan2(P[:, 1], P[:, 0]))
RATE = (P[:, 0] * 0.7 * np.cos(TS) + P[:, 1] * 1.5 * np.sin(TS)) / R ** 2
assert np.max(np.abs(R ** 2 * RATE - 1.05)) < 1e-12
assert np.max(np.abs(np.gradient(TH, TS)[2:-2] - RATE[2:-2])) < 2e-3
DOT = range(0, 400, 25)

ALT = ("Two panels. The first shows an ellipse around the origin with sixteen dots, which are far apart near the long "
       "ends and close together at the flat sides as seen in angle. The second shows the distance to the right and the "
       "angle upward: a curve that swings twice between two distances while it rises by one full turn, with the same "
       "dots, and a dashed copy of it a little higher.")


@figure("c8-symn-cyclic", size=(5.2, 2.6), panels=2, share=False, ratios=(1.25, 1.0), aspect="auto", alt=ALT)
def cyclic(a, b):
    a.axes(-1.8, 1.9, -1.35, 1.35, xlabel="x", ylabel="y", xticks=(), yticks=(), zero="")
    a.curve(points(P), closed=True) if False else a.curve(points(P))
    for j in DOT:
        a.point(points(P)[j], color="ink", r=1.5)
    b.axes(0, 1.8, 0, 7.6, xlabel="r", ylabel=r"\theta", xticks=(0.7, 1.5), yticks=(math.pi, 2 * math.pi),
           yticklabels=(r"\pi", r"2\pi"), zero="")
    b.curve(points(np.column_stack([R, TH + 0.8])), color="muted", width=style.CONSTR, dash="dashed")
    b.curve(points(np.column_stack([R, TH])))
    for j in DOT:
        b.point((float(R[j]), float(TH[j])), color="ink", r=1.5)
