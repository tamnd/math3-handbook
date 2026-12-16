"""G1, Chapter 5, fig:tcpt-fip. Closed sets with the finite intersection property and a common point.

The space is the closed disc of radius 2.2 about 0. The four closed sets F_1, ..., F_4 are closed discs of radius
R_i about the centres C_i. The program checks that each F_i lies in the space, that each two and each three of the
sets meet (on a grid), and that all four contain the common point P, drawn as the shaded point.
"""

import itertools
import math

import numpy as np

from mhb.figlib import FULL, figure

BIG = 2.2
DISCS = [((-0.75, 0.55), 1.05), ((0.8, 0.6), 1.1), ((0.65, -0.8), 1.15), ((-0.7, -0.7), 1.1)]
P = (0.05, -0.02)
assert all(math.dist(c, (0, 0)) + r <= BIG for c, r in DISCS)
assert all(math.dist(c, P) <= r for c, r in DISCS)
G = [(x, y) for x in np.linspace(-BIG, BIG, 89) for y in np.linspace(-BIG, BIG, 89)]
for k in (2, 3):
    for part in itertools.combinations(DISCS, k):
        assert any(all(math.dist(c, g) <= r for c, r in part) for g in G)
COLS = ["series1", "series2", "series3", "series4"]
ALT = ("A large circle holding four overlapping circles labelled F_1 to F_4, one in each quarter. All four discs "
       "overlap in a shaded common area near the centre, where a dot marks a common point.")


def disc(c, r, n=120):
    return [(c[0] + r * math.cos(t), c[1] + r * math.sin(t)) for t in np.linspace(0, 2 * math.pi, n, endpoint=False)]


def common(n=240):
    """The boundary of the intersection of the discs, found along rays from P (the set is convex and holds P)."""
    pts = []
    for t in np.linspace(0, 2 * math.pi, n, endpoint=False):
        d = np.array([math.cos(t), math.sin(t)])
        best = math.inf
        for ctr, r in DISCS:
            w = np.array(P) - np.array(ctr)
            b = w @ d
            best = min(best, -b + math.sqrt(b * b - (w @ w - r * r)))
        pts.append(tuple(np.array(P) + best * d))
    return pts


@figure("g1-tcpt-fip", size=(FULL * 0.75, 2.4), alt=ALT)
def fip(c):
    c.view(-2.4, 2.4, -2.4, 2.4)
    c.circle((0, 0), BIG, color="muted", width=0.8)
    c.region(common(), color="series5", k=0.6)
    for k, (ctr, r) in enumerate(DISCS):
        c.circle(ctr, r, color=COLS[k], width=1.0)
        lab = np.array(ctr) * 1.55
        c.label(tuple(lab), "F_%d" % (k + 1), pos="center", size="footnotesize", color=COLS[k])
    c.point(P, r=2.0)
