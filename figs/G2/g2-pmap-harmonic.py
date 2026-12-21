"""G2, Chapter 9, fig:pmap-harmonic. The complete quadrangle and the harmonic quadruple.

P, Q, R, S are four points, no three on a line. A = PQ . RS and B = PS . QR. The diagonals PR and QS meet the line AB
at C and D. The program computes the points by cross products and checks that (A, B; C, D) = -1.
"""

import numpy as np

from mhb.figlib import figure

P, Q, R, S = (np.array(p, float) for p in ((0.0, 0.0), (2.4, 0.0), (1.9, 1.3), (0.6, 1.6)))


def h(p):
    return np.array([p[0], p[1], 1.0])


def meet(p, q, r, s):
    v = np.cross(np.cross(h(p), h(q)), np.cross(h(r), h(s)))
    return v[:2] / v[2]


A = meet(P, Q, R, S)
B = meet(P, S, Q, R)
C = meet(P, R, A, B)
D = meet(Q, S, A, B)


def cross_ratio(a, b, c, d):
    t = lambda x: np.dot(x - a, b - a) / np.dot(b - a, b - a)
    a_, b_, c_, d_ = 0.0, 1.0, t(c), t(d)
    return (c_ - a_) * (d_ - b_) / ((c_ - b_) * (d_ - a_))


assert abs(cross_ratio(A, B, C, D) + 1) < 1e-9

ALT = ("Four points P, Q, R, S in general position, with the six lines that join them. The lines PQ and RS meet at A, "
       "the lines PS and QR meet at B. The line AB is drawn in colour. The diagonal PR meets it at C and the diagonal "
       "QS meets it at D.")


@figure("g2-pmap-harmonic", size=(4.2, 2.4), alt=ALT)
def harmonic(c):
    c.segment(P, A, width=0.6)
    c.segment(S, A, width=0.6)
    c.segment(P, B, width=0.6)
    c.segment(Q, B, width=0.6)
    c.segment(P, C, color="muted", width=0.6)
    c.segment(Q, D, color="muted", width=0.6)
    ends = sorted([A, B, C, D], key=lambda p: p[0])
    c.segment(ends[0] - 0.08 * (ends[-1] - ends[0]), ends[-1] + 0.08 * (ends[-1] - ends[0]),
              color="accent", width=1.2)
    for p, n, pos in ((P, "P", "below left"), (Q, "Q", "below"), (R, "R", 72), (S, "S", "left")):
        c.point(p, n, pos=pos, halo=n == "R")
    for p, n in ((A, "A"), (B, "B"), (C, "C"), (D, "D")):
        c.point(p, n, pos="above", color="accent")
