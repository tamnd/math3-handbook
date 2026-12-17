"""G3, Chapter 9, fig:lgb-girard.

The proof of Girard's theorem (thm:lgb-girard) by lunes, on the unit sphere drawn as a thin shell so that the back
half shows through. The triangle T has the vertices A, B, C at the latitudes and longitudes (70 d, 20 d),
(5 d, -25 d) and (10 d, 60 d), as in fig:lgb-opening.
(a) T and the three great circles of its sides.
(b) The lune at A with the angle alpha that contains T, and the opposite lune, which contains -T.
(c) The six lunes of the three angles together: they cover T and -T three times (dark) and the rest of the sphere
once (light).

The method: the lune at the vertex P from the side PQ to the side PR is the patch
cos(t) P + sin(t) (cos(s a) e + sin(s a) f) for 0 <= t <= pi and 0 <= s <= 1, where e is the unit tangent of PQ at
P, f is the unit tangent at a right angle to e toward PR, and a is the angle at P. The program checks that this
patch passes through Q and R, and it counts the lunes over 20000 random points of the sphere: every point lies in
one or three of the six lunes, and the mean count is 1 + 4 E / (4 pi), where E is the excess of T.
"""

import math

import numpy as np

from g3kit import Scene, grid
from mhb.figlib import FULL, figure


def sph(lat, lon):
    a, b = math.radians(lat), math.radians(lon)
    return np.array([math.cos(a) * math.cos(b), math.cos(a) * math.sin(b), math.sin(a)])


def ball(u, v):
    return np.array([math.cos(v) * math.cos(u), math.cos(v) * math.sin(u), math.sin(v)])


def unit(w):
    return w / np.linalg.norm(w)


A, B, C = sph(70, 20), sph(5, -25), sph(10, 60)
VERTS = [(A, B, C), (B, C, A), (C, A, B)]


def lune_frame(P, Q, R):
    e = unit(Q - (P @ Q) * P)
    g = unit(R - (P @ R) * P)
    a = math.acos(e @ g)
    f = unit(g - (g @ e) * e)
    return e, f, a


def lune(P, Q, R, sign=1.0, r=1.004):
    e, f, a = lune_frame(P, Q, R)
    return lambda t, s: sign * r * (math.cos(t) * P + math.sin(t) * (math.cos(s * a) * e + math.sin(s * a) * f))


ANG = [lune_frame(*v)[2] for v in VERTS]
EXCESS = sum(ANG) - math.pi
for P, Q, R in VERTS:
    e, f, a = lune_frame(P, Q, R)
    tq = math.acos(P @ Q)
    assert np.allclose(lune(P, Q, R, r=1)(tq, 0), Q)
    assert np.allclose(lune(P, Q, R, r=1)(math.acos(P @ R), 1), R)


def inside(p, P, Q, R):
    """p lies in the lune at P that contains the triangle, or in the opposite lune."""
    n1, n2 = np.cross(P, Q), np.cross(P, R)
    return (p @ n1) * (R @ n1) * (p @ n2) * (Q @ n2) > 0


rng = np.random.default_rng(9)
pts = rng.normal(size=(20000, 3))
pts /= np.linalg.norm(pts, axis=1)[:, None]
counts = np.array([sum(inside(p, *v) for v in VERTS) for p in pts])
assert set(counts) == {1, 3}
assert abs(counts.mean() - (1 + EXCESS / math.pi)) < 0.02


def great(P, Q, r=1.003):
    e, f = unit(P), unit(Q - (P @ Q) * P)
    return [r * (math.cos(t) * e + math.sin(t) * f) for t in np.linspace(0, 2 * math.pi, 145)]


def tri(u, v):
    p = (1 - u) * A + u * ((1 - v) * B + v * C)
    return 1.005 * unit(p)


SHELL = grid(ball, 0, 2 * math.pi, -math.pi / 2, math.pi / 2, 48, 24)
ALT = ("Three panels, each a see-through sphere. Left: a curved triangle and the three great circles of its sides. "
       "Middle: the two opposite wedges between two of the circles, one holding the triangle and the other "
       "holding its mirror image on the far side. Right: the whole sphere lightly shaded, as all six wedges cover it, "
       "with the triangle and its mirror image dark, as three wedges cover each of them.")


def anti(u, v):
    return -tri(u, v)


def panel(ax, lunes, tris, shell="muted"):
    s = Scene(ax)
    s.surface(SHELL, color=shell, edge=shell, width=0.03, k=(0.6, 0.95), opacity=0.55)
    m = len(s.items)
    for f in lunes:
        s.surface(grid(f, 0, math.pi, 0, 1, 24, 8), color="accent", edge=None, k=(0.5, 0.75), opacity=0.6)
    for f in tris:
        s.surface(grid(f, 0, 1, 0, 1, 10, 10), color="accent", edge="accent", width=0.02, k=(0.3, 0.55),
                  opacity=0.85)
    s.items[m:] = [(d + 0.08, kind, data) for d, kind, data in s.items[m:]]
    for P, Q, _ in VERTS:
        s.curve(great(P, Q), bias=0.1, color="ink", width=0.5)
    for p in (A, B, C):
        s.dot(p, r=0.03, bias=0.2)
    s.draw()


@figure("g3-lgb-girard", size=(FULL, 2.1), panels=3, share=False, view=(15, 20), alt=ALT)
def girard(a, b, c):
    panel(a, [], [tri])
    a.label(tri(0.55, 0.5), "T", pos="center")
    panel(b, [lune(*VERTS[0]), lune(*VERTS[0], sign=-1.0)], [])
    b.label(A, r"\alpha", pos="below", size="footnotesize")
    b.label(tri(0.55, 0.5), "T", pos="center")
    b.label(anti(0.55, 0.5), "-T", pos="center")
    panel(c, [], [tri, anti], shell="accent")
    c.label(tri(0.55, 0.5), "T", pos="center")
    c.label(anti(0.55, 0.5), "-T", pos="center")
