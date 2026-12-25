"""G6, Chapter 8, fig:acrv-chord. Addition on y^2 = x^3 + 1 and on a torus.

(a) P = (0, 1), Q = (-1, 0) and R = (2, 3) on the line y = x + 1, and P + Q = (2, -3). (b) The subgroup of order 6 of
the torus: 0, u, ..., 5u. If R has the class u, then P = 2R has 2u and Q = 3R has 3u, and P + Q = -R has 5u. The
program checks the points, the line and the sums modulo 6.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

P, Q, R = (0, 1), (-1, 0), (2, 3)
S = (R[0], -R[1])
assert all(y * y == x ** 3 + 1 for x, y in (P, Q, R, S)) and all(y == x + 1 for x, y in (P, Q, R))
CLASS = {"R": 1, "P": 2, "Q": 3}
assert sum(CLASS.values()) % 6 == 0 and (CLASS["P"] + CLASS["Q"]) % 6 == 5 == -CLASS["R"] % 6
W1, W2 = (6.0, 0.0), (1.6, 4.2)


def torus(k, v=0.0):
    return (k * W1[0] / 6 + v * W2[0], v * W2[1])


ALT = ("(a) Axes with an accent curve open to the right. A line goes through Q, P and R from left to right, and a "
       "dashed vertical line goes through R above and the hollow point P + Q below. (b) A tinted parallelogram. On "
       "its lower side are the points 0, u, 2u, 3u, 4u, 5u. The points u, 2u, 3u are filled dots marked R, P, Q, and "
       "5u is a hollow dot marked P + Q.")


@figure("g6-acrv-chord", size=(FULL * 0.95, 2.4), panels=2, share=False, alt=ALT)
def plot(a, b):
    a.axes(-1.9, 3.2, -4.4, 4.4, xticks=[], yticks=[], over=0.2, zero="")
    ys = np.linspace(-4.3, 4.3, 241)
    a.curve([(math.copysign(abs(y * y - 1) ** (1 / 3), y * y - 1), y) for y in ys], color="accent")
    a.segment((-1.8, -0.8), (3.0, 4.0), color="ink", width=0.9)
    a.segment((2, -4.3), (2, 4.3), color="ink", width=0.7, dash="dashed")
    a.point(Q, "Q", pos="above left", r=2.2, size="footnotesize", gap=4)
    a.point(P, "P", pos="above left", r=2.2, size="footnotesize", gap=4)
    a.point(R, "R", pos="above left", r=2.2, size="footnotesize", gap=5)
    a.point(S, "P + Q", pos="left", r=2.2, size="footnotesize", gap=7, hollow=True)
    b.region([torus(0), torus(6), torus(6, 1), torus(0, 1)], color="accent", k=0.88)
    for p, q in ((torus(0), torus(6)), (torus(6), torus(6, 1)), (torus(6, 1), torus(0, 1)), (torus(0, 1), torus(0))):
        b.segment(p, q, color="ink", width=0.8)
    for k, name in enumerate(("0", "u", "2u", "3u", "4u", "5u")):
        filled = k in CLASS.values()
        b.point(torus(k), name, pos="below", r=2.2 if filled or k == 5 else 1.4, hollow=k == 5, size="footnotesize")
    for name, k in list(CLASS.items()) + [("P + Q", 5)]:
        b.label(torus(k), name, pos="above", size="footnotesize", gap=5)
