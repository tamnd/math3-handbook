"""G5, Chapter 2, fig:fgrp-sphere-loop. A loop on the sphere S^2 pushed off a point N.

The sphere is seen from F = (0, -cos 20 deg, sin 20 deg), with the right vector A and the up vector B. A point (X, Y) of
the open unit disc stands for the point X A + Y B + sqrt(1 - X^2 - Y^2) F of the front hemisphere. The loop is
gamma(s) = (0, -0.2) + (0.5 + 0.08 sin 8 pi s) (sin 2 pi s, -cos 2 pi s) in these coordinates, so x_0 = gamma(0) and
N = gamma(1/4). (a) The loop gamma, which passes through N. (b) The points gamma(j/6), j = 0, ..., 6, joined by arcs of
great circles. The program checks that gamma lies in the front hemisphere and passes through N, that consecutive
points gamma(j/6) are less than a quarter circle apart, so each arc is the short arc in an open hemisphere, and that
the new loop stays at distance more than 0.05 from N.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

EL = math.radians(20)
F = np.array([0.0, -math.cos(EL), math.sin(EL)])
A = np.array([1.0, 0.0, 0.0])
B = np.cross(F, A)


def chart(X, Y):
    return X * A + Y * B + math.sqrt(1 - X * X - Y * Y) * F


def gamma(s):
    rho = 0.5 + 0.08 * math.sin(8 * math.pi * s)
    return chart(rho * math.sin(2 * math.pi * s), -0.2 - rho * math.cos(2 * math.pi * s))


def arc(p, q, n=40):
    w = math.acos(max(-1.0, min(1.0, p @ q)))
    return [(math.sin((1 - t) * w) * p + math.sin(t * w) * q) / math.sin(w) for t in np.linspace(0, 1, n)]


def screen(p):
    return np.array([p @ A, p @ B])


S = np.linspace(0, 1, 401)
X0, NP = gamma(0), gamma(0.25)
assert all(gamma(s) @ F > 0 for s in S)
assert np.allclose(gamma(1), X0)
CORNERS = [gamma(j / 6) for j in range(7)]
assert all(CORNERS[j] @ CORNERS[j + 1] > math.cos(math.pi / 2) for j in range(6))
NEW = [p for j in range(6) for p in arc(CORNERS[j], CORNERS[j + 1])]
DIST = min(math.acos(min(1.0, p @ NP)) for p in NEW)
assert DIST > 0.05

ALT = ("Two pictures of a sphere with its equator. On the left a wavy closed curve on the front of the sphere that "
       "starts at a point x_0 near the bottom and passes through a marked point N on the right. On the right the "
       "same curve faint and dashed, and a new closed curve made of six arcs of great circles through six marked "
       "points of the old one. The new curve passes inside N and misses it.")


def sphere(c):
    c.region([(math.cos(t), math.sin(t)) for t in np.linspace(0, 2 * math.pi, 145)], color="accent")
    c.circle((0, 0), 1.0, color="ink", width=0.7)
    eq = [np.array([math.cos(u), math.sin(u), 0.0]) for u in np.linspace(0, 2 * math.pi, 181)]
    front = [screen(p) for p in eq if p @ F >= 0]
    back = [screen(p) for p in eq if p @ F < 0]
    c.path(sorted(front, key=lambda q: q[0]), color="muted", width=0.5)
    c.path(sorted(back, key=lambda q: q[0]), color="muted", width=0.5, dash="dashed")


def marks(c):
    c.point(screen(X0), "x_0", pos="below", r=1.6)
    c.point(screen(NP), "N", pos="right", r=1.6)


@figure("g5-fgrp-sphere-loop", size=(FULL * 0.8, 2.2), panels=2, alt=ALT)
def plot(a, b):
    sphere(a)
    a.curve([screen(gamma(s)) for s in S], color="accent", width=1.2)
    a.arrow(screen(gamma(0.6)), screen(gamma(0.602)), color="accent", width=1.0)
    marks(a)
    sphere(b)
    b.path([screen(gamma(s)) for s in S], color="muted", width=0.5, dash="dashed")
    b.path([screen(p) for p in NEW], color="accent", width=1.2)
    for p in CORNERS[1:6]:
        b.point(screen(p), r=1.3, color="accent")
    marks(b)
