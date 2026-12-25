"""P8, Chapter 11, fig:aps-section. The longest chords of a thin convex set in the plane.

The set is a polygon. For a direction u one end of a longest chord can be moved to a corner, so the program looks at the chords
from the corners. It checks this with the radial function of the difference set for 720 directions. It computes the mean of
the greatest length over all directions and the diameter, which are printed in the caption.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

K = np.array([(-1.6, -0.35), (0.2, -0.5), (1.5, -0.1), (1.7, 0.2), (0.4, 0.45), (-1.2, 0.1)])
EDGES = [(K[i], K[(i + 1) % len(K)] - K[i]) for i in range(len(K))]


def reach(p, u):
    """The largest a >= 0 with p + a u in the polygon, whose corners run counterclockwise."""
    best = math.inf
    for q, e in EDGES:
        normal = np.array([e[1], -e[0]])
        slope = normal @ u
        if slope > 1e-12:
            best = min(best, max(0.0, float(normal @ (q - p)) / slope))
    return best


def chord(theta):
    u = np.array([math.cos(theta), math.sin(theta)])
    return max(((reach(p, sign * u), tuple(p), tuple(p + reach(p, sign * u) * sign * u)) for p in K for sign in (1, -1)),
               key=lambda c: c[0])


THETA = np.linspace(0, math.pi, 721)
LENGTH = np.array([chord(t)[0] for t in THETA])
DIFFERENCES = np.array([p - q for p in K for q in K if p is not q])
for t, v in zip(THETA, LENGTH):
    # v u is in the difference set and 1.0001 v u is not: compare the support functions in all edge directions.
    u = np.array([math.cos(t), math.sin(t)])
    normals = [s * np.array([e[1], -e[0]]) for _, e in EDGES for s in (1, -1)]
    gap = min(float((DIFFERENCES @ n).max() - v * (n @ u)) for n in normals)
    assert -1e-9 < gap < 1e-6
MEAN = float((LENGTH[:-1].sum()) / 720)
DIAMETER = max(float(np.linalg.norm(p - q)) for p in K for q in K)
print("mean", MEAN, "diameter", DIAMETER)
assert round(MEAN, 2) == 1.47 and round(DIAMETER, 2) == 3.35
# The curve has its corners at the directions of the differences of two corners of the polygon.
CORNERS = [math.atan2(d[1], d[0]) for d in DIFFERENCES]
CURVE = [(t, chord(t)[0]) for t in sorted([*map(float, THETA[::4]), *(t for t in CORNERS if 0 < t < math.pi)])]
assert math.isclose(max(v for _, v in CURVE), DIAMETER, rel_tol=1e-9)
TWO = [chord(0.25), chord(1.9)]

ALT = ("(a) A thin polygon that is much wider than high, with one long chord that is nearly horizontal and one short chord "
       "that is steep. (b) A curve over the angle from 0 to pi that has a peak near the left end, falls to a flat part with small values and "
       "rises again at the right end. A dashed horizontal line shows the mean, far below the peak.")


@figure("p8-aps-section", size=(0.85 * FULL, 1.6), panels=2, aspect="auto", alt=ALT)
def section(a, b):
    a.aspect = "equal"
    a.view(-1.9, 1.9, -0.9, 0.9)
    a.region([tuple(map(float, p)) for p in K], color="accent", edge="ink", width=0.9)
    for _, p, q in TWO:
        a.segment(tuple(map(float, p)), tuple(map(float, q)), color="accent", width=1.2)
        a.point(tuple(map(float, p)), color="ink", r=1.4)
        a.point(tuple(map(float, q)), color="ink", r=1.4)
    b.axes(0, math.pi, 0, 3.6, xlabel=r"\theta", ylabel="", xticks=[math.pi / 2, math.pi],
           xticklabels=[r"\frac\pi2", r"\pi"], yticks=[1, 2, 3], origin=(0, 0), over=0.12, zero="")
    b.segment((0, MEAN), (math.pi, MEAN), color="ink", width=0.8, dash="dashed")
    b.curve(CURVE, color="accent", width=1.2)
