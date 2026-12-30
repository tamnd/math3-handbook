"""G27, Chapter 1, fig:pean-chains. Stages 0, 1 and 2 of the proof of lem:pean-small-paths.

The points come from a fixed smooth curve g, as a stand-in for points of a Peano continuum. Stage 0 has the times 0, 1
with x = g(0) and y = g(1). Stage 1 adds the times 1/4, 2/4, 3/4 and stage 2 the times j/16. The grey sets are
ellipses: one around x and y at stage 0 and 1, and one around each pair of consecutive points of stage 1 at stage 2.
The program checks that each grey set contains the chain points that the proof puts in it, and that the diameters of
the grey sets of stage 2 are less than half the diameter of the set of stage 1, as the choice eta_k = eps 2^(-k-3)
asks.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def g(s):
    return np.array([s, 0.22 * math.sin(2 * math.pi * s) + 0.08 * math.sin(6 * math.pi * s)])


def ellipse(p, q, pts, pad=0.05):
    """An ellipse with axis along pq that contains all pts: centre, unit axis, half axes a, b."""
    m = (p + q) / 2
    u = (q - p) / np.linalg.norm(q - p)
    v = np.array([-u[1], u[0]])
    d = np.array([[(x - m) @ u, (x - m) @ v] for x in pts])
    a = np.abs(d[:, 0]).max() + pad
    b = (np.abs(d[:, 1]) / np.sqrt(1 - (d[:, 0] / a) ** 2)).max() + pad
    return m, u, v, a, b


def inside(e, x):
    m, u, v, a, b = e
    return ((x - m) @ u / a) ** 2 + ((x - m) @ v / b) ** 2 < 1


def outline(e, n=96):
    m, u, v, a, b = e
    t = np.linspace(0, 2 * math.pi, n, endpoint=False)
    return [m + a * math.cos(s) * u + b * math.sin(s) * v for s in t]


T1 = [j / 4 for j in range(5)]
T2 = [j / 16 for j in range(17)]
P1 = [g(s) for s in T1]
P2 = [g(s) for s in T2]
BIG = ellipse(P1[0], P1[-1], [g(s) for s in np.linspace(0, 1, 81)])
SMALL = [ellipse(P1[k], P1[k + 1], [g(s) for s in np.linspace(T1[k], T1[k + 1], 21)], pad=0.03) for k in range(4)]
assert all(inside(BIG, p) for p in P1)
for k, e in enumerate(SMALL):
    assert all(inside(e, P2[j]) for j in range(4 * k, 4 * k + 5))
    assert 2 * e[3] < BIG[3]

ALT = ("Three panels, each with two points x and y. In the first two panels a grey oval set contains them. The first panel joins x and y by a segment. The "
       "second puts three more points between them inside the grey set and joins the five points by a polygon. The "
       "third puts four small grey sets around consecutive points and a finer polygon of seventeen points inside them.")


@figure("g27-pean-chains", size=(FULL * 0.9, 1.5), panels=3, alt=ALT)
def plot(a, b, c):
    for cv, stage in ((a, 0), (b, 1), (c, 2)):
        if stage < 2:
            cv.region(outline(BIG), color="muted", k=0.8)
        else:
            for e in SMALL:
                cv.region(outline(e), color="muted", k=0.8)
        pts = [P1[0], P1[-1]] if stage == 0 else (P1 if stage == 1 else P2)
        cv.curve(pts, width=0.9)
        for p in pts[1:-1]:
            cv.point(p, r=1.3)
        cv.point(P1[0], "x", pos="left", r=1.7)
        cv.point(P1[-1], "y", pos="right", r=1.7)
        cv.label((0.5, -0.5), f"stage {stage}", pos="center", size="footnotesize", math=False)
        cv.view(-0.2, 1.2, -0.56, 0.42)
