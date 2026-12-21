"""G2, Chapter 12, fig:erl-three-reflections. One isometry f = T R S as three reflections in three planes.

S is the reflection in the line x2 = 0, R the rotation by the angle 1 about e3, and T the translation by the distance 1
along x2 = 0, on S^2 (eps = 1), in E^2 (eps = 0) and on H^2 (eps = -1). The first mirror m1 comes from the formula (*)
for w = f(e3); then r_{m1} f is the rotation by pi - 1 about e3, which is r_{m2} r_{m3}. The program checks the
numbers of ex:erl-milestone, checks f = r_{m1} r_{m2} r_{m3} in each plane, and checks that f keeps the distances of
the corners of the triangle T0.
"""

import math

import numpy as np

from erlkit import E3, chart, dist, first_mirror, line_in_box, line_in_disc, mirror, point
from mhb.figlib import FULL, figure
from sphkit import View, circle, slerp, unit

S = np.diag([1.0, -1.0, 1.0])
R = np.array([[math.cos(1), -math.sin(1), 0], [math.sin(1), math.cos(1), 0], [0, 0, 1]])
T = {1: np.array([[math.cos(1), 0, math.sin(1)], [0, 1, 0], [-math.sin(1), 0, math.cos(1)]]),
     0: np.array([[1.0, 0, 1], [0, 1, 0], [0, 0, 1]]),
     -1: np.array([[math.cosh(1), 0, math.sinh(1)], [0, 1, 0], [math.sinh(1), 0, math.cosh(1)]])}
F = {e: T[e] @ R @ S for e in T}
M1 = {e: first_mirror(F[e] @ E3) for e in T}
M2 = np.array([-math.cos(0.5), math.sin(0.5), 0.0])
M3 = np.array([0.0, 1.0, 0.0])
ROT = np.array([[math.cos(math.pi - 1), -math.sin(math.pi - 1), 0], [math.sin(math.pi - 1), math.cos(math.pi - 1), 0],
                [0, 0, 1]])

# the numbers of ex:erl-milestone
assert np.allclose(M1[1], [0.8415, 0, -0.4597], atol=5e-5)
assert np.allclose(M1[0], [1, 0, -0.5], atol=1e-12)
assert np.allclose(M1[-1], [1.1752, 0, -0.5431], atol=5e-5)
# the line of m1 in H^2 is the chord u1 = tanh 1/2 of the Klein model
assert abs(-M1[-1][2] / M1[-1][0] - math.tanh(0.5)) < 1e-12
for e in T:
    A1 = mirror(M1[e], e) @ F[e]
    assert np.allclose(A1 @ E3, E3)
    assert np.allclose(A1, ROT, atol=1e-12)
    assert np.allclose(mirror(M2, e) @ mirror(M3, e), ROT, atol=1e-12)
    assert np.allclose(mirror(M1[e], e) @ mirror(M2, e) @ mirror(M3, e), F[e], atol=1e-12)

T0 = {e: [E3, point(e, 0.45, 0.25), point(e, 0.3, 1.45)] for e in T}
for e in T:
    for i in range(3):
        for j in range(i):
            assert abs(dist(e, F[e] @ T0[e][i], F[e] @ T0[e][j]) - dist(e, T0[e][i], T0[e][j])) < 1e-12

V = View(55, -75)
assert all(V.front(p) for p in T0[1] + [F[1] @ p for p in T0[1]])

ALT = ("Three panels: a sphere, a plane and a disc. In each, a small shaded triangle T0 has a corner at the base point "
       "o, and an outlined triangle f of T0 has its corner f of o at the distance 1 to the right. The first mirror m1 "
       "crosses halfway between o and f of o. The mirrors m2 and m3 pass through o: m3 is the horizontal line through "
       "o and f of o, and m2 is a steep line through o. On the sphere the mirrors are great circles, and in the disc "
       "they are chords.")

BOX = (-0.75, 1.45, -0.75, 0.85)


def label_at(c, a, b, name, t, pos):
    a, b = np.asarray(a), np.asarray(b)
    c.label(a + t * (b - a), name, pos=pos, size="footnotesize")


def flat(c, e):
    clip = (lambda m: line_in_box(m, BOX)) if e == 0 else line_in_disc
    if e == -1:
        c.circle((0, 0), 1.0, color="ink", width=0.8)
    m1pos = "left" if e == -1 else "right"  # in the disc, the circle runs close on the right of m_1
    for m, name, t, pos in ((M1[e], "m_1", 0.12, m1pos), (M2, "m_2", 0.9, "left"), (M3, "m_3", 0.1, "above")):
        a, b = sorted(clip(m), key=lambda p: (round(p[1], 9), p[0]))
        c.segment(a, b, color="muted", width=0.7)
        label_at(c, a, b, name, t, pos)
    t0 = [chart(p) for p in T0[e]]
    c.region(t0)
    c.polygon(t0, color="accent", width=1.0)
    c.polygon([chart(F[e] @ p) for p in T0[e]], color="accent", width=1.0)
    c.point(t0[0], "o", pos="below right")
    c.point(chart(F[e] @ E3), "f(o)", pos="below" if e == -1 else "below left")


def tri(c, pts, shade):
    side = slerp(pts[0], pts[1], 30) + slerp(pts[1], pts[2], 30)[1:] + slerp(pts[2], pts[0], 30)[1:]
    if shade:
        V.region(c, side)
    V.curve(c, side, color="accent", width=1.0, back=False)


@figure("g2-erl-three-reflections", size=(FULL, 2.0), panels=3, alt=ALT)
def three(a, b, c):
    V.outline(a)
    for m, name, key, pos in ((M1[1], "m_1", lambda q: -q[1], "below"), (M2, "m_2", lambda q: q[1], "above"),
                              (M3, "m_3", lambda q: -q[0], "left")):
        pts = [V.P(p) for p in circle(unit(m)) if V.front(p)]
        V.curve(a, circle(unit(m)), color="muted", width=0.7, back=False)
        a.label(max(pts, key=key), name, pos=pos, size="footnotesize")
    tri(a, T0[1], True)
    tri(a, [F[1] @ p for p in T0[1]], False)
    V.point(a, E3, "o", pos="below")
    V.point(a, F[1] @ E3, "f(o)", pos="below left")
    flat(b, 0)
    flat(c, -1)
