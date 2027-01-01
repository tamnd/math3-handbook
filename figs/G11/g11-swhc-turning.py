"""G11, Chapter 2, fig:swhc-turning. A unit vector carried once round a loop comes back as its negative.

The loop is the ellipse omega(t) = (A cos t, B sin t) in a surface X, drawn as a blob. At omega(t) the fibre of the line bundle is
the line through omega(t) in the direction d(t) = cos(t/2) n(t) + sin(t/2) tau(t), with the unit normal n(t) and the unit tangent
tau(t) of the ellipse. So the line turns by half a turn relative to the loop. The program checks that d is a unit vector, that
d(2 pi) = -d(0), and that the blob contains the loop and all drawn fibres. It draws twelve fibres, the carried vector 0.42 d(t) on
each, the start vector v = 0.42 d(0) and the end vector 0.42 d(2 pi) = -v at the same point x_0.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

TAU = 2 * math.pi
A, B = 2.0, 1.1
H = 0.42                      # the half length of a fibre, and the length of the carried vector
NF = 12


def om(t):
    return np.array([A * math.cos(t), B * math.sin(t)])


def tang(t):
    v = np.array([-A * math.sin(t), B * math.cos(t)])
    return v / np.linalg.norm(v)


def norm(t):
    v = np.array([B * math.cos(t), A * math.sin(t)])
    return v / np.linalg.norm(v)


def d(t):
    return math.cos(t / 2) * norm(t) + math.sin(t / 2) * tang(t)


def blob(s):
    r = 1 + 0.06 * math.cos(3 * s) + 0.04 * math.sin(2 * s)
    return np.array([2.75 * r * math.cos(s), 1.78 * r * math.sin(s)])


def inside(p):
    """p lies inside the blob: the blob is star-shaped about 0, so compare with the point of the blob in the direction of p."""
    s = math.atan2(p[1] / 1.78, p[0] / 2.75)
    for _ in range(40):                                            # solve atan2 of blob(s) = the angle of p
        q = blob(s)
        s += math.atan2(p[1], p[0]) - math.atan2(q[1], q[0])
    return np.linalg.norm(p) < np.linalg.norm(blob(s)) - 0.05


for t in np.linspace(0, TAU, 49):
    assert abs(np.linalg.norm(d(t)) - 1) < 1e-12
    assert abs(np.dot(norm(t), tang(t))) < 1e-12
    for e in (-H, H):
        assert inside(om(t) + e * d(t))
assert np.allclose(d(TAU), -d(0))
TS = [TAU * k / NF for k in range(NF)]
X0 = om(0)

ALT = ("An oval region marked X, with a closed curve omega inside it that runs counterclockwise, and a point x_0 at the right end "
       "of the curve. Twelve short grey segments cross the curve, one at each of twelve points. Going round, the segments turn "
       "slowly, and after one turn a segment has made half a turn. On each segment a small arrow shows the carried vector. At x_0 "
       "the arrow v points out of the curve, and the arrow -v, the vector after one turn, points into it.")


@figure("g11-swhc-turning", size=(FULL, 2.4), alt=ALT)
def turning(a):
    a.region([blob(s) for s in np.linspace(0, TAU, 145)], color="series3", edge="muted", width=0.7)
    a.curve([om(t) for t in np.linspace(0, TAU, 145)], color="series1", width=1.2)
    t0, t1 = 0.55 * math.pi, 0.62 * math.pi
    a.path([om(t) for t in np.linspace(t0, t1, 6)], color="series1", width=1.2, arrow="->")
    for t in TS:
        p = om(t)
        a.segment(p - H * d(t), p + H * d(t), color="muted", width=0.8)
        if t > 0:
            a.arrow(p, p + H * d(t), color="ink", width=0.7)
    a.arrow(X0, X0 + H * d(0), color="series1", width=1.1, label="v", pos="right")
    a.arrow(X0, X0 + H * d(TAU), color="series2", width=1.1, label="-v", pos="left")
    a.point(X0, color="ink")
    a.label(X0, "x_0", pos="below right", gap=4)
    a.label(om(0.3 * math.pi) + 0.02, r"\omega", pos="above right", color="series1", gap=3)
    a.label(blob(0.78 * math.pi), "X", pos="below right", gap=6)
