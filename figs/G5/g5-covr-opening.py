"""G5, Chapter 4, fig:covr-opening. The helix over the circle, with an evenly covered arc and the lift of a loop.

The point t of the line sits at h(t) = (cos 2 pi t, sin 2 pi t, Z0 + K t) in space, above the point
p(t) = (cos 2 pi t, sin 2 pi t, 0) of the circle; t runs over [-0.4, 2.95]. The open arc U of the circle is the set of
the points p(t) with t in (0.7, 0.88), and its preimage is the union of the open intervals (k + 0.7, k + 0.88), drawn
on the helix for k = -1, 0, 1, 2. The loop omega_1(s) = (cos 2 pi s, sin 2 pi s) at x_0 = (1, 0) lifts from 0 to the
path s -> s, from 0 to 1. The picture is an orthographic projection from azimuth -62 degrees and elevation 24
degrees; parts behind the axis are drawn thin. The program checks that p maps each interval of the stack onto U, that
the intervals are disjoint, that p o lift = omega_1, and that the integers 0, 1, 2 lie straight above x_0.
"""

import math

import numpy as np

from mhb.figlib import HALF, figure

Z0, K = 1.2, 0.36
AZ, EL = math.radians(-62), math.radians(24)
E = np.array([math.cos(EL) * math.cos(AZ), math.cos(EL) * math.sin(AZ), math.sin(EL)])
A = np.array([-math.sin(AZ), math.cos(AZ), 0.0])
B = np.cross(E, A)
U0, U1 = 0.7, 0.88
SHEETS = (-1, 0, 1, 2)
T0, T1 = -0.4, 2.95


def h(t):
    return np.array([math.cos(2 * math.pi * t), math.sin(2 * math.pi * t), Z0 + K * t])


def p(t):
    return np.array([math.cos(2 * math.pi * t), math.sin(2 * math.pi * t), 0.0])


def omega(s):
    return np.array([math.cos(2 * math.pi * s), math.sin(2 * math.pi * s), 0.0])


def screen(q):
    return np.array([q @ A, q @ B])


def front(q):
    return q[0] * E[0] + q[1] * E[1] >= 0


S = np.linspace(0, 1, 201)
for s in S:
    assert np.allclose(p(s), omega(s))
for k in SHEETS:
    assert T0 <= k + U0 and k + U1 <= T1
    for t in np.linspace(k + U0, k + U1, 50):
        assert np.allclose(p(t), p(t - k))
    assert all(front(h(t)) for t in np.linspace(k + U0, k + U1, 50))
for k1, k2 in zip(SHEETS, SHEETS[1:]):
    assert k1 + U1 < k2 + U0
X0 = np.array([1.0, 0.0, 0.0])
for k in (0, 1, 2):
    assert np.allclose(h(k)[:2], X0[:2])

ALT = ("A helix above a flat circle drawn as an ellipse. A short arc U of the circle is thick, and above it four "
       "short thick arcs of the helix lie one above the other, a stack over U. The points 0, 1 and 2 of the helix "
       "lie straight above the point x_0 of the circle. The part of the helix from 0 to 1 is thick and is the lift "
       "of the loop omega_1. An arrow p points down from the helix to the circle.")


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


@figure("g5-covr-opening", size=(HALF * 1.35, 2.9), alt=ALT)
def plot(c):
    split(c, [h(t) for t in np.linspace(T0, T1, 701)], 0.7, "muted")
    split(c, [h(s) for s in S], 1.6, "ink")
    split(c, [p(t) for t in np.linspace(0, 1, 241)], 0.9, "ink")
    for k in SHEETS:
        c.path([screen(h(t)) for t in np.linspace(k + U0, k + U1, 40)], color="accent", width=2.0)
    c.path([screen(p(t)) for t in np.linspace(U0, U1, 40)], color="accent", width=2.0)
    for t in (U0, U1):
        c.point(screen(p(t)), r=1.6, hollow=True, color="accent")
    for k in (0, 1, 2):
        c.segment(screen(h(k)), screen(X0), color="muted", width=0.4, dash="dashed")
        c.point(screen(h(k)), str(k), pos="right", r=1.6, halo=True)
    c.point(screen(X0), "x_0", pos="below right", r=1.6)
    c.label(screen(p((U0 + U1) / 2)), "U", pos="below", color="accent")
    c.label(screen(h(T1)), "\\mathbb{R}", pos="above")
    c.label(screen(h(0.5)), "\\tilde{\\omega}_1", pos="left", halo=True)
    c.label(screen(p(0.5)), "S^1", pos="left")
    left = np.array([-0.85, 0.0])
    c.arrow(screen(h(0.5)) + left, screen(p(0.5)) + left + np.array([0, 0.3]), width=0.7, label="p", pos="left",
            at=0.5)
