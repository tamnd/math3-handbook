"""G5, Chapter 3, fig:svk-opening. Do the loops a and b of the figure eight commute?

(a) The figure eight, two unit circles that touch at x_0, with the loop a . b drawn just inside the circles: first
round the left circle, then round the right circle. The marks 1 and 2 give the order. (b) The loop b . a, the same
circles in the other order. (c) The square of the torus with the word a b a^{-1} b^{-1}, read counterclockwise from
the lower left corner. The path a . b, drawn just inside the square, runs along the bottom and then up the right
side; the path b . a runs up the left side and then along the top. Both go from the lower left corner to the upper
right corner, and the straight-line homotopy of the square slides one onto the other; three of its middle paths are
drawn grey. The program checks that the word glues the four corners into one point, so that both paths are loops in
the torus, and that the middle paths of the homotopy stay in the square.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

# The corners of the square and the gluing of the word a b a^{-1} b^{-1}.
LL, LR, UR, UL = "LL", "LR", "UR", "UL"
EDGES = {"a": [(LL, LR), (UL, UR)], "b": [(LL, UL), (LR, UR)]}
parent = {v: v for v in (LL, LR, UR, UL)}


def find(v):
    while parent[v] != v:
        v = parent[v]
    return v


for (s1, e1), (s2, e2) in EDGES.values():
    parent[find(s2)] = find(s1)
    parent[find(e2)] = find(e1)
assert len({find(v) for v in parent}) == 1

S = 1.0
P = {LL: np.array([-S, -S]), LR: np.array([S, -S]), UR: np.array([S, S]), UL: np.array([-S, S])}


def ab(s):
    """The path a . b: bottom then right side, at time s in [0, 1]."""
    return P[LL] + 2 * s * (P[LR] - P[LL]) if s <= 0.5 else P[LR] + (2 * s - 1) * (P[UR] - P[LR])


def ba(s):
    """The path b . a: left side then top."""
    return P[LL] + 2 * s * (P[UL] - P[LL]) if s <= 0.5 else P[UL] + (2 * s - 1) * (P[UR] - P[UL])


def H(s, t):
    return (1 - t) * ab(s) + t * ba(s)


for t in (0.25, 0.5, 0.75):
    for s in np.linspace(0, 1, 41):
        assert np.max(np.abs(H(s, t))) <= S + 1e-12
    assert np.allclose(H(0, t), P[LL]) and np.allclose(H(1, t), P[UR])

ALT = ("Three pictures. The first two show a figure eight, two circles that touch at a point x zero. In the first a "
       "loop runs round the left circle, marked 1, and then round the right circle, marked 2. In the second the "
       "order is the other way. The third shows a square with arrows on its sides: a on the bottom and top, b on the "
       "left and right. A thick path goes along the bottom and up the right side, a second thick path goes up the "
       "left side and along the top, and grey paths between them fill the square.")

R = 1.0
IN = 0.82


def eight(c, first):
    """The figure eight with the loop that runs the circle `first` (-1 left, 1 right) first."""
    for sgn in (-1, 1):
        c.circle((sgn * R, 0), R, color="muted", width=0.6)
    for k, sgn in enumerate((first, -first)):
        cx = sgn * R
        # the loop runs counterclockwise on the left circle and clockwise on the right one, starting at x_0
        a0 = 0 if sgn < 0 else 180
        arc = [(cx + IN * R * math.cos(math.radians(a0 + d * (-sgn))), IN * R * math.sin(math.radians(a0 + d * (-sgn))))
               for d in np.linspace(30, 330, 60)]
        c.curve(arc, color="accent", width=1.1)
        mid = arc[30]
        nxt = arc[32]
        c.arrow(mid, nxt, color="accent", width=1.1)
        c.label((cx - sgn * 0.0, 0), str(k + 1), pos="center", size="footnotesize")
        c.label((cx, R), "a" if sgn < 0 else "b", pos="above", size="footnotesize")
    c.point((0, 0), "x_0", pos="below", r=1.8, halo=True)


@figure("g5-svk-opening", size=(FULL * 0.95, 1.55), panels=3, ratios=(1.6, 1.6, 1.0), alt=ALT)
def plot(a, b, c):
    eight(a, -1)
    eight(b, 1)
    c.region([P[LL], P[LR], P[UR], P[UL]], color="accent")
    for letter, pairs in EDGES.items():
        for p, q in pairs:
            p, q = P[p], P[q]
            c.segment(p, q, color="ink", width=0.8)
            c.arrow(p + 0.4 * (q - p), p + 0.55 * (q - p), width=0.8)
            m = (p + q) / 2
            pos = "below" if p[1] == q[1] and p[1] < 0 else "above" if p[1] == q[1] else \
                "left" if p[0] < 0 else "right"
            c.label(m, letter, pos=pos, size="footnotesize")
    for t in (0.25, 0.5, 0.75):
        c.path([H(s, t) for s in np.linspace(0, 1, 41)], color="muted", width=0.5, dash="dashed")
    d = 0.09
    c.path([P[LL] + (d, d), P[LR] + (-d, d), P[UR] + (-d, d)], color="accent", width=1.5)
    c.path([P[LL] + (d, d), P[UL] + (d, -d), P[UR] + (-d, -d)], color="ink", width=1.5)
    for v in P.values():
        c.point(v, r=1.8, color="accent")
    c.label(P[LR] + np.array([-0.35, 0.35]), r"a \cdot b", pos="center", size="footnotesize", color="accent", halo=True)
    c.label(P[UL] + np.array([0.35, -0.35]), r"b \cdot a", pos="center", size="footnotesize", halo=True)
