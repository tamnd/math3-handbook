"""G9, Chapter 2, fig:trnv-retraction. A neighbourhood of short normal segments with its retraction.

N is the union of the x-axis and the curve y = 2/x, x > 0. At the point with the first coordinate x the normal segment has
the half length r(x) = min(0.42, 0.75/x). The program checks that the segments of the drawing do not meet each other, that
the marked point is on the normal line of its foot, and that no point of N is nearer to it than the foot.
"""

import numpy as np

from mhb.figlib import FULL, figure

LEFT, RIGHT = -1.0, 7.0


def r(x):
    return 0.42 if x <= 0.75 / 0.42 else 0.75 / x


def curve(x):
    return np.array([x, 2 / x])


def normal(x):
    n = np.array([2 / x ** 2, 1.0])
    return n / np.linalg.norm(n)


AX = np.linspace(LEFT, RIGHT, 41)
CX = np.concatenate([np.linspace(0.62, 1.2, 9)[:-1], np.linspace(1.2, RIGHT, 27)])
AXIS = [(np.array([x, -r(x)]), np.array([x, r(x)])) for x in AX]
BEND = [(curve(x) - r(x) * normal(x), curve(x) + r(x) * normal(x)) for x in CX]


def cross(p, q):
    return p[0] * q[1] - p[1] * q[0]


def meet(s, t):
    (a, b), (c, d) = s, t
    return (cross(b - a, c - a) * cross(b - a, d - a) <= 0) and (cross(d - c, a - c) * cross(d - c, b - c) <= 0)


ALL = AXIS + BEND
assert not any(meet(ALL[i], ALL[j]) for i in range(len(ALL)) for j in range(i))
X0 = 1.75
FOOT = curve(X0)
Y0 = FOOT + 0.36 * normal(X0)
FINE = np.array([curve(x) for x in np.linspace(0.3, 9, 20001)])
assert np.linalg.norm(FINE - Y0, axis=1).min() > 0.36 - 1e-6 and Y0[1] > 0.36

ALT = ("A horizontal line and a falling curve that comes near the line at the right. Each has a shaded band made of short "
       "segments at right angles to it. The bands get thinner to the right and do not meet. A dot in the upper band is "
       "joined by an arrow to its foot on the curve.")


@figure("g9-trnv-retraction", size=(FULL * 0.95, 2.1), alt=ALT)
def retraction(c):
    for band in (AXIS, BEND):
        c.region([tuple(p) for p, _ in band] + [tuple(q) for _, q in reversed(band)], color="series1", k=0.82)
        for p, q in band:
            c.segment(tuple(p), tuple(q), color="muted", width=0.35)
    c.segment((LEFT, 0), (RIGHT, 0), color="series1", width=1.5)
    c.path([tuple(curve(x)) for x in np.linspace(CX[0], RIGHT, 121)], color="series1", width=1.5)
    c.arrow(tuple(Y0), tuple(FOOT + 0.05 * normal(X0)), color="series2", width=1.0)
    c.point(tuple(Y0), "u", pos="above right", color="series2")
    c.segment(tuple(FOOT), tuple(FOOT - 0.5 * normal(X0)), color="ink", width=0.6)
    c.point(tuple(FOOT), color="ink")
    c.label(tuple(FOOT - 0.5 * normal(X0)), r"\rho(u)", pos="left", gap=2)
    c.label((RIGHT, 0), "N", pos="right", color="series1", gap=4)
    c.label((RIGHT, 2 / RIGHT + 0.12), "N", pos="right", color="series1", gap=4)
    c.label((3.6, 2 / 3.6 + 0.2), "U", pos="above right", gap=4)
