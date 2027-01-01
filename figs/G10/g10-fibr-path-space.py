"""G10, Chapter 2, fig:fibr-path-space. A point (a, gamma) of E_f and the lift of a homotopy.

Left: the space A, a smooth closed blob, with a point a. Right: the space B, a second blob, with the point f(a) and
a path gamma(s) = f(a) + (2.0 s, 0.6 sin(pi s)) that starts there (thick, first series colour). The map p sends
(a, gamma) to the end gamma(1). A homotopy in B that starts at gamma(1) has the track h(t) = gamma(1) + (0.6 t,
-0.5 t^2) (dashed, second series colour); the lift of the homotopy extends gamma by this track. An arrow f runs
from A to B. The program checks that gamma starts at f(a), that the track starts at gamma(1), and that all points
lie inside their blobs.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

TH = np.linspace(0, 2 * math.pi, 181)


def blob(cx, cy, rx, ry, wob):
    r = 1 + wob * np.sin(3 * TH + 0.7)
    return np.stack([cx + rx * r * np.cos(TH), cy + ry * r * np.sin(TH)], axis=1)


def inside(p, cx, cy, rx, ry, wob):
    x, y = (p[0] - cx) / rx, (p[1] - cy) / ry
    th = math.atan2(y, x)
    return math.hypot(x, y) < 1 + wob * math.sin(3 * th + 0.7)


BA = (0.0, 0.0, 1.0, 0.8, 0.08)
BB = (4.2, 0.0, 2.2, 1.25, 0.06)
a = np.array([0.1, 0.05])
fa = np.array([3.0, -0.2])
S = np.linspace(0, 1, 81)
gamma = fa + np.stack([2.0 * S, 0.6 * np.sin(math.pi * S)], axis=1)
TT = np.linspace(0, 1, 41)
track = gamma[-1] + np.stack([0.6 * TT, -0.5 * TT ** 2], axis=1)

assert np.allclose(gamma[0], fa) and np.allclose(track[0], gamma[-1])
assert inside(a, *BA)
assert all(inside(p, *BB) for p in gamma) and all(inside(p, *BB) for p in track)

ALT = ("Two blobs. The left blob, labelled A, holds a point a. The right blob, labelled B, holds the point f of a, "
       "from which a thick coloured path gamma runs to the right and ends at the point gamma of one, labelled p of "
       "a gamma. From there a dashed curve in a second colour continues the path: the track of a homotopy. A "
       "curved arrow labelled f goes from the left blob to the right blob.")


@figure("g10-fibr-path-space", size=(FULL * 0.9, 2.2), alt=ALT)
def plot(c):
    c.region(blob(*BA[:4], BA[4]), color="series1", k=0.9, edge="muted", width=0.6)
    c.region(blob(*BB[:4], BB[4]), color="series2", k=0.9, edge="muted", width=0.6)
    c.label((-0.75, 0.75), "A", pos="above left", gap=2)
    c.label((6.1, 1.0), "B", pos="above right", gap=2)
    c.point(a, label="a", pos="below", r=1.6)
    c.path(gamma, color="series1", width=1.6)
    c.path(track, color="series2", width=1.1, dash="dashed")
    c.point(fa, label="f(a)", pos="below", r=1.6)
    c.point(gamma[-1], label=r"\gamma(1) = p(a, \gamma)", pos="above", r=1.6, size="footnotesize")
    c.label(gamma[40], r"\gamma", pos="above", gap=3)
    c.arrow((0.55, 0.2), (2.75, -0.1), label="f", pos="above", at=0.5)
    c.view(-1.3, 6.9, -1.55, 1.65)
