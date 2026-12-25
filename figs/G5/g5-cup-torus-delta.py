"""G5, Chapter 10, fig:cup-torus-delta. The Delta complex of the torus with the cocycles alpha and beta as curves.

The unit square has a on the bottom and the top from left to right, b on both sides upwards and the diagonal c from
(0, 0) to (1, 1), which cuts it into sigma = [(0,0), (1,0), (1,1)] and tau = [(0,0), (0,1), (1,1)], as in Section 6.3.
The vertical curve A' at x = 0.6 stands for alpha = a* + c*, and the horizontal curve B' at y = 0.4 for
beta = b* + c*. In each triangle a solid arrow, parallel to the front edge d_2 and 0.13 inside it, marks the front
edge, and a dashed arrow marks the back edge d_0. The program checks that A' crosses a and c once each and misses b,
that B' crosses b and c once each and misses a, that the two cochains vanish on a + b - c, and that the front and back
edges are a, b for sigma and b, a for tau.
"""

import numpy as np

from mhb.figlib import FULL, figure

SIDES = {"a": [((0, 0), (1, 0)), ((0, 1), (1, 1))], "b": [((0, 0), (0, 1)), ((1, 0), (1, 1))], "c": [((0, 0), (1, 1))]}
TRIS = {r"\sigma": ((0, 0), (1, 0), (1, 1)), r"\tau": ((0, 0), (0, 1), (1, 1))}
XA, YB = 0.6, 0.4


def name(p, q):
    return next(x for x, segs in SIDES.items() if (tuple(p), tuple(q)) in segs)


def crossings(curve_p, curve_q):
    """The letters of the edges that the segment curve_p curve_q crosses in its interior, glued copies counted once."""
    out = []
    for x, segs in SIDES.items():
        hit = 0
        for p, q in segs:
            p, q = np.array(p, float), np.array(q, float)
            m = np.array([q - p, -(np.array(curve_q) - np.array(curve_p))]).T
            if abs(np.linalg.det(m)) < 1e-12:
                continue
            s, t = np.linalg.solve(m, np.array(curve_p) - p)
            if 0 <= s <= 1 and 0 <= t <= 1:
                hit += 1
        out.append((x, hit))
    return dict(out)


A_HITS = crossings((XA, 0.0), (XA, 1.0))     # the ends lie on the two copies of a, which are one edge
B_HITS = crossings((0.0, YB), (1.0, YB))
assert A_HITS == {"a": 2, "b": 0, "c": 1} and B_HITS == {"a": 0, "b": 2, "c": 1}
ALPHA, BETA = {"a": 1, "b": 0, "c": 1}, {"a": 0, "b": 1, "c": 1}
assert ALPHA["a"] + ALPHA["b"] - ALPHA["c"] == 0 == BETA["a"] + BETA["b"] - BETA["c"]
FB = {k: (name(t[0], t[1]), name(t[1], t[2])) for k, t in TRIS.items()}
assert FB == {r"\sigma": ("a", "b"), r"\tau": ("b", "a")}
assert YB < XA                                   # A' and B' meet inside sigma, below the diagonal

ALT = ("A square cut by the diagonal c into a lower triangle sigma and an upper triangle tau. The bottom and the top "
       "are the edge a, the two sides the edge b. A vertical coloured line A prime crosses the bottom, the diagonal "
       "and the top; a dashed horizontal line B prime in a second colour crosses the two sides and the diagonal. The "
       "two lines meet in one dot, in sigma. In sigma a solid arrow runs along the bottom and a dashed arrow along "
       "the right side; in tau a solid arrow runs along the left side and a dashed arrow along the top.")


@figure("g5-cup-torus-delta", size=(FULL * 0.5, 2.3), alt=ALT)
def plot(c):
    c.region([(0, 0), (1, 0), (1, 1), (0, 1)], color="series1", k=0.92)
    for x, segs in SIDES.items():
        for p, q in segs:
            p, q = np.array(p, float), np.array(q, float)
            c.segment(p, q, width=0.8)
            c.arrow(p + 0.2 * (q - p), p + 0.3 * (q - p), width=0.9)
            m = p + 0.25 * (q - p)
            if x == "c":
                c.label(m, x, pos="above left", size="footnotesize")
            else:
                out = m - np.array([0.5, 0.5])
                c.label(m, x, pos=float(np.degrees(np.arctan2(out[1], out[0]))), size="footnotesize")
    c.segment((XA, 0), (XA, 1), color="series1", width=1.3)
    c.segment((0, YB), (1, YB), color="series2", width=1.3, dash="dashed")
    c.label((XA, 1.0), "A'", pos="above", color="series1", size="footnotesize")
    c.label((1.0, YB), "B'", pos="right", color="series2", size="footnotesize")
    for k, t in TRIS.items():
        P = [np.array(v, float) for v in t]
        ctr = sum(P) / 3
        for (p, q), dash in (((P[0], P[1]), "solid"), ((P[1], P[2]), "dashed")):
            inward = ctr - (p + q) / 2
            off = 0.13 * inward / np.linalg.norm(inward)
            c.arrow(p + 0.3 * (q - p) + off, p + 0.62 * (q - p) + off, color="ink", width=0.7, dash=dash)
        c.label(ctr + (ctr - np.array([0.5, 0.5])) * 0.25, k, pos="center", size="footnotesize", halo=True)
    for p in ((0, 0), (1, 0), (1, 1), (0, 1)):
        c.point(p, r=1.8)
    c.point((XA, YB), r=2.2)
    c.view(-0.2, 1.2, -0.2, 1.2)
