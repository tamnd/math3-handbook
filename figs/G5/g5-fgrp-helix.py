"""G5, Chapter 2, fig:fgrp-helix. The real line as a helix over the circle, with a loop of degree 2 and its lift.

The point t of the line sits at h(t) = (cos 2 pi t, sin 2 pi t, Z0 + K t) in space, above the point
p(t) = (cos 2 pi t, sin 2 pi t, 0) of the circle; t runs over [-0.25, 2.45]. The loop is f(s) = (cos 4 pi s, sin 4 pi s),
twice round the circle from x_0 = (1, 0), and its lift from 0 is f~(s) = 2 s. The picture is an orthographic projection
from azimuth -62 degrees and elevation 24 degrees; parts of the helix and of the circle behind the axis are drawn thin.
The program checks that p(f~(s)) = f(s), that f~(0) = 0 and f~(1) = 2, and that the points 0, 1 and 2 of the helix lie
straight above x_0.
"""

import math

import numpy as np

from mhb.figlib import HALF, figure

Z0, K = 0.8, 0.42
AZ, EL = math.radians(-62), math.radians(24)
E = np.array([math.cos(EL) * math.cos(AZ), math.cos(EL) * math.sin(AZ), math.sin(EL)])
A = np.array([-math.sin(AZ), math.cos(AZ), 0.0])
B = np.cross(E, A)


def h(t):
    return np.array([math.cos(2 * math.pi * t), math.sin(2 * math.pi * t), Z0 + K * t])


def p(t):
    return np.array([math.cos(2 * math.pi * t), math.sin(2 * math.pi * t), 0.0])


def f(s):
    return np.array([math.cos(4 * math.pi * s), math.sin(4 * math.pi * s), 0.0])


def lift(s):
    return 2 * s


def screen(q):
    return np.array([q @ A, q @ B])


def front(q):
    return q[0] * E[0] + q[1] * E[1] >= 0


S = np.linspace(0, 1, 201)
for s in S:
    assert np.allclose(p(lift(s)), f(s))
assert lift(0) == 0 and lift(1) == 2
X0 = np.array([1.0, 0.0, 0.0])
for k in (0, 1, 2):
    assert np.allclose(h(k)[:2], X0[:2])

ALT = ("A helix above a flat circle drawn as an ellipse. On the helix three points 0, 1 and 2, one above the "
       "other, straight above the point x_0 of the circle. The part of the helix from 0 to 2 is thick and marked "
       "with the lift of f; the circle is marked f. An arrow p points down from the helix to the circle.")


def split(c, pts, thick, color):
    """Draw a curve in space, thick in front of the axis and thin behind it."""
    cur, state = [], None
    for q in pts:
        fr = front(q)
        if state is not None and fr != state:
            c.path(cur + [screen(q)], color=color, width=thick if state else thick * 0.45)
            cur = []
        cur.append(screen(q))
        state = fr
    c.path(cur, color=color, width=thick if state else thick * 0.45)


@figure("g5-fgrp-helix", size=(HALF * 1.25, 2.7), alt=ALT)
def plot(c):
    split(c, [h(t) for t in np.linspace(-0.25, 2.45, 601)], 0.8, "ink")
    split(c, [h(lift(s)) for s in S], 1.6, "accent")
    split(c, [p(t) for t in np.linspace(0, 1, 241)], 1.2, "accent")
    for k in (0, 1, 2):
        c.segment(screen(h(k)), screen(X0), color="muted", width=0.4, dash="dashed")
        c.point(screen(h(k)), str(k), pos="right", r=1.6, halo=True)
    c.point(screen(X0), "x_0", pos="below right", r=1.6)
    c.label(screen(h(2.45)), "\\mathbb{R}", pos="above")
    c.label(screen(h(1.83)), "\\tilde{f}", pos="below")
    c.label(screen(p(0.83)), "f", pos="below")
    c.label(screen(p(0.58)), "S^1", pos="left")
    left = np.array([-0.3, 0.0])
    c.arrow(screen(h(0.58)) + left, screen(p(0.58)) + left + np.array([0, 0.25]), width=0.7, label="p", pos="left",
            at=0.5)
