"""G16, Chapter 8, fig:cntc-ellipsoid. The Reeb flow on the boundary of E(1, sqrt 2).

(a) An orbit on a torus, as a line of slope 1/sqrt 2 in the square of the two angles. (b) The two closed orbits. The
program asserts that the pieces of the orbit are the flow modulo 1, that the orbit does not come back to its start, and
that the two circles have the areas 1 and sqrt 2.
"""

import math

import numpy as np

from mhb.figlib import figure, style

A, B, TIME = 1.0, math.sqrt(2), 9.0
cuts = sorted({0.0, TIME} | {k * A for k in range(1, 10) if k * A < TIME} | {k * B for k in range(1, 10) if k * B < TIME})
pieces = []
for s, t in zip(cuts, cuts[1:]):
    m = (s + t) / 2
    base = np.array([math.floor(m / A), math.floor(m / B)])
    p, q = np.array([s / A, s / B]) - base, np.array([t / A, t / B]) - base
    assert min(p.min(), q.min()) > -1e-9 and max(p.max(), q.max()) < 1 + 1e-9
    assert math.isclose((q - p)[1] / (q - p)[0], A / B)
    pieces.append((p, q))
near = [math.dist((0, 0), (k * A / A - round(k * A / A), k * A / B - round(k * A / B))) for k in range(1, 10)]
assert min(near) > 0.04
R1, R2 = math.sqrt(A / math.pi), math.sqrt(B / math.pi)
w = np.linspace(0, 2 * math.pi, 2001)
for r, T in ((R1, A), (R2, B)):
    q, p = r * np.cos(w), r * np.sin(w)
    form = (q[:-1] * p[1:] - p[:-1] * q[1:]) / 2
    assert math.isclose(form.sum(), T, rel_tol=1e-5)

ALT = ("Two panels. On the left a square with the sides theta 1 and theta 2 is filled by parallel line pieces that rise to "
       "the right with a slope less than 1. On the right two shaded discs with arrows that run counterclockwise on "
       "their boundaries, a smaller one of area 1 and a larger one of area root 2.")


@figure("g16-cntc-ellipsoid", size=(5.2, 2.2), panels=2, ratios=(1.35, 3.1), alt=ALT)
def draw(a, b):
    a.path([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=style.AXIS, closed=True)
    for p, q in pieces:
        a.segment(p, q, color="series1", width=0.9)
    p, q = pieces[0]
    a.arrow(p, 0.6 * q, color="series1", width=0.9)
    a.point((0, 0), color="ink", r=2.0)
    a.label((0.5, 0), r"\theta_1", pos="below")
    a.label((0, 0.5), r"\theta_2", pos="left")
    a.view(-0.22, 1.08, -0.3, 1.2)
    a.caption = "a torus"
    x2 = 1.72
    for x, r, col, area, j in ((0, R1, "series2", "1", 1), (x2, R2, "series3", r"\sqrt2", 2)):
        b.region(np.stack([x + r * np.cos(w[::20]), r * np.sin(w[::20])], axis=-1), color=col, k=0.85)
        b.path([(x - 0.8, 0), (x + 0.85, 0)], color="muted", width=style.AXIS, arrow="->")
        b.path([(x, -0.72), (x, 0.8)], color="muted", width=style.AXIS, arrow="->")
        b.circle((x, 0), r, color=col, width=1.4)
        for d in (0.25, 1.25):
            t = np.linspace(math.pi * d - 0.05, math.pi * d + 0.05, 3)
            b.path(np.stack([x + r * np.cos(t), r * np.sin(t)], axis=-1), color=col, width=1.4, arrow="->")
        b.label((x + 0.85, 0), f"q_{j}", pos="below")
        b.label((x, 0.8), f"p_{j}", pos="right")
        b.label((x - 0.24, -0.22), area, pos="center", color=col)
    b.view(-0.85, 2.72, -0.75, 0.9)
    b.caption = "the two closed orbits"
