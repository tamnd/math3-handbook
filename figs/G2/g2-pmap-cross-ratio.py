"""G2, Chapter 9, fig:pmap-cross-ratio. Four lines through a point cut by two transversals.

Four lines pass through O. The line l meets them at A, B, C, D and the line m at A', B', C', D'. The perspectivity
from O maps one range onto the other, so the two cross ratios agree (prop:pmap-perspectivity-projective). The program
computes both and checks the equality.
"""

import numpy as np

from mhb.figlib import figure

O = np.array([0.0, 2.6])
DIRS = [np.array([np.cos(t), np.sin(t)]) for t in np.radians((-120, -100, -78, -55))]
L = (np.array([-2.0, 0.0]), np.array([3.0, 0.0]))
M = (np.array([-2.0, 1.55]), np.array([3.0, 0.45]))


def hit(line, d):
    p, q = line
    u = q - p
    t, s = np.linalg.solve(np.column_stack([d, -u]), p - O)
    return O + t * d


def cross_ratio(pts):
    a, b, c, d = pts
    t = lambda x: np.dot(x - a, b - a) / np.dot(b - a, b - a)
    a_, b_, c_, d_ = 0.0, 1.0, t(c), t(d)
    return (c_ - a_) * (d_ - b_) / ((c_ - b_) * (d_ - a_))


PL = [hit(L, d) for d in DIRS]
PM = [hit(M, d) for d in DIRS]
assert abs(cross_ratio(PL) - cross_ratio(PM)) < 1e-9

ALT = ("A point O at the top with four lines going down from it. A horizontal line l below meets the four lines at A, "
       "B, C, D. A slanted line m, drawn in colour, meets them at A', B', C', D', between O and l.")


@figure("g2-pmap-cross-ratio", size=(4.0, 2.4), alt=ALT)
def cross(c):
    for p in PL:
        c.segment(O, O + 1.1 * (p - O), width=0.6)
    c.segment(PL[0] - (0.5, 0), PL[-1] + (0.5, 0))
    u = (PM[-1] - PM[0]) / np.linalg.norm(PM[-1] - PM[0])
    c.segment(PM[0] - 0.5 * u, PM[-1] + 0.5 * u, color="accent", width=1.2)
    c.label(PL[-1] + (0.5, 0), r"\ell", pos="right")
    c.label(PM[-1] + 0.5 * u, "m", pos="right", color="accent")
    c.point(O, "O", pos="above")
    for p, q, n in zip(PL, PM, "ABCD"):
        # The ray from O goes on below the line; the label sits on the other side of it.
        c.point(p, n, pos="below right" if p[0] < O[0] else "below left")
        c.point(q, n + "'", pos="below left", color="accent")
