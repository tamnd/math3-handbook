"""A6, Chapter 13, fig:csa-norm. The norm on the pure quaternions of (-1, -1)_R (a sphere) and of (1, 1)_R (a cone).

For v = x1 i + x2 j + x3 ij in (a, b)_k the norm is N(v) = v vbar = -a x1^2 - b x2^2 + ab x3^2. Left: a = b = -1,
so N(v) = x1^2 + x2^2 + x3^2, and the points with N(v) = 1 form the unit sphere (drawn by its outline and its
equator). Right: a = b = 1, so N(v) = x3^2 - x1^2 - x2^2, and the points with N(v) = 0 form the cone x3^2 =
x1^2 + x2^2 (drawn by two circles and the two lines of its outline). The program computes v vbar with the multiplication of
(a, b)_k, checks that it is the scalar N(v), checks N = 1 on the points drawn on the sphere and N = 0 on the points
drawn on the cone, and checks that a nonzero point v of the cone is a zero divisor: v v = -v vbar = 0.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def qmul(x, y, a, b):
    return (x[0] * y[0] + a * x[1] * y[1] + b * x[2] * y[2] - a * b * x[3] * y[3],
            x[0] * y[1] + x[1] * y[0] + b * (x[3] * y[2] - x[2] * y[3]),
            x[0] * y[2] + x[2] * y[0] + a * (x[1] * y[3] - x[3] * y[1]),
            x[0] * y[3] + x[3] * y[0] + x[1] * y[2] - x[2] * y[1])


def norm(v, a, b):
    x1, x2, x3 = v
    return -a * x1 ** 2 - b * x2 ** 2 + a * b * x3 ** 2


def check(v, a, b):
    q, qbar = (0.0, *v), (0.0, *(-t for t in v))
    prod = qmul(q, qbar, a, b)
    assert all(abs(t) < 1e-12 for t in prod[1:]) and abs(prod[0] - norm(v, a, b)) < 1e-12
    return prod[0]


T = np.linspace(0, 2 * math.pi, 73)
EQUATOR = [(math.cos(t), math.sin(t), 0.0) for t in T]
MERIDIAN = [(math.cos(t), 0.0, math.sin(t)) for t in T]
for v in EQUATOR + MERIDIAN:
    assert abs(check(v, -1, -1) - 1) < 1e-12
RIMS = [[(h * math.cos(t), h * math.sin(t), h) for t in T] for h in (1.0, -1.0)]
for v in [p for rim in RIMS for p in rim]:
    assert abs(check(v, 1, 1)) < 1e-12
    sq = qmul((0.0, *v), (0.0, *v), 1, 1)
    assert all(abs(t) < 1e-12 for t in sq)          # v v = 0, so v is a zero divisor

ALT = ("Two pictures in space with axes labelled i, j and ij. Left: the unit sphere, drawn by its outline and its "
       "equator, where the norm x1 squared plus x2 squared plus x3 squared equals 1. Right: a double cone around the "
       "ij axis, drawn by two circles and the two lines of its outline through the origin, where x3 squared equals x1 squared plus x2 "
       "squared, so the norm is 0.")

LABELS = ("i", "j", "ij")


@figure("a6-csa-norm", size=(FULL, 2.5), panels=2, view=(-55, 20), alt=ALT)
def norm_fig(left, right):
    left.axes3(1.45, labels=LABELS)
    cam = left.camera
    # the outline of the sphere: the circle of radius 1 in the plane at right angles to the eye
    e = cam.eye
    u = np.cross(e, [0, 0, 1.0])
    u /= np.linalg.norm(u)
    w = np.cross(e, u)
    outline = [tuple(math.cos(t) * u + math.sin(t) * w) for t in T]
    assert all(abs(check(p, -1, -1) - 1) < 1e-12 for p in outline)
    left.path(outline, color="accent", width=0.9)
    for k in range(len(T) - 1):               # the equator: solid in front, dashed behind
        p, q = EQUATOR[k], EQUATOR[k + 1]
        mid = (np.asarray(p) + np.asarray(q)) / 2
        left.segment(p, q, color="accent", width=0.6, dash="solid" if cam.depth(mid) >= 0 else "dashed")
    left.label((0.0, 0.0, -1.75), r"N(v) = 1", pos="center", size="footnotesize")

    right.axes3(1.45, labels=LABELS)
    for rim in RIMS:
        right.path(rim, color="accent", width=0.8)
    e = right.camera.eye                       # the two lines of the outline: e1 cos t + e2 sin t = e3
    r, phi = math.hypot(e[0], e[1]), math.atan2(e[1], e[0])
    for t in (phi + math.acos(e[2] / r), phi - math.acos(e[2] / r)):
        p = (math.cos(t), math.sin(t), 1.0)
        assert abs(check(p, 1, 1)) < 1e-12 and abs(e[0] * p[0] + e[1] * p[1] - e[2]) < 1e-12
        right.segment(p, tuple(-x for x in p), color="accent", width=0.6)
    right.label((0.0, 0.0, -1.75), r"N(v) = 0", pos="center", size="footnotesize")
