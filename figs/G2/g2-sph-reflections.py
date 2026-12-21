"""G2, Chapter 7, fig:sph-reflections. An isometry of the sphere as a product of three reflections.

The isometry f is the reflection in the great circle XY followed by two rotations, so its determinant is -1, and it
is not itself a reflection. As in the proof of thm:sph-three-reflections: sigma_1 swaps f(X)
and X; sigma_2 swaps the image of Y and Y, and fixes X; the result fixes X and Y and reverses orientation, so it is
the reflection sigma_3 in the great circle XY. The program checks each step.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from sphkit import View, circle, slerp, sph, unit

V = View(20, 30)
e = V.eye


def rot(axis, t):
    a = unit(axis)
    K = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]])
    return np.eye(3) + math.sin(t) * K + (1 - math.cos(t)) * K @ K


def refl(n):
    n = unit(n)
    return np.eye(3) - 2 * np.outer(n, n)


X, Y, Z = sph(38, 18), sph(52, 48), sph(28, 50)
F = rot(e, math.radians(100)) @ rot(V.up, math.radians(-30)) @ refl(np.cross(X, Y))
assert abs(np.linalg.det(F) + 1) < 1e-12
T = [X, Y, Z]
fT = [F @ p for p in T]

S1 = refl(fT[0] - X)
T1 = [S1 @ p for p in fT]
assert np.allclose(T1[0], X)
assert np.linalg.norm(T1[1] - Y) > 0.3
S2 = refl(T1[1] - Y)
assert np.allclose(S2 @ X, X)
T2 = [S2 @ p for p in T1]
assert np.allclose(T2[0], X) and np.allclose(T2[1], Y)
nXY = unit(np.cross(X, Y))
S3 = refl(nXY)
assert np.allclose(S3 @ T2[2], Z)
assert np.allclose(S3 @ S2 @ S1 @ F, np.eye(3))
assert all(V.front(p) for p in T + fT + T1 + T2)

ALT = ("Three panels, each a sphere with a shaded triangle XYZ. Left: a second triangle, the image of XYZ under an "
       "isometry f, and a great circle, the mirror sigma 1, that swaps f of X and X. Middle: the image of that "
       "triangle under sigma 1 has the corner X in common with XYZ, and a second mirror through X swaps its next "
       "corner with Y. Right: the triangle now shares the side XY with XYZ and is its mirror image in the great "
       "circle through X and Y, which is the third mirror.")


def tri(c, pts, shade):
    side = slerp(pts[0], pts[1], 30) + slerp(pts[1], pts[2], 30)[1:] + slerp(pts[2], pts[0], 30)[1:]
    if shade:
        V.region(c, side)
    V.curve(c, side, color="accent" if shade else "ink", width=1.1, back=False)


POS = ("left", "above", "right")


def mirror(c, n, name, at, pos="right"):
    V.curve(c, circle(unit(n)), color="muted", width=0.7, back=False)
    c.label(V.P(at), name, pos=pos, size="footnotesize")


@figure("g2-sph-reflections", size=(FULL, 2.0), panels=3, alt=ALT)
def reflections(a, b, c):
    for cv in (a, b, c):
        V.outline(cv)
    tri(a, T, True)
    tri(a, fT, False)
    mirror(a, fT[0] - X, r"\sigma_1", _on(unit(fT[0] - X)), pos="below")  # sigma_1 runs level there
    for p, s, w in zip(T, "XYZ", POS):
        V.point(a, p, s, pos=w)
    V.point(a, fT[0], "f(X)", pos="below")

    tri(b, T, True)
    tri(b, T1, False)
    mirror(b, T1[1] - Y, r"\sigma_2", _on(unit(T1[1] - Y)))
    for p, s, w in zip(T, "XYZ", ("above", "above", "right")):
        V.point(b, p, s, pos=w, halo=s == "X")

    tri(c, T, True)
    tri(c, T2, False)
    mirror(c, nXY, r"\sigma_3", _on(nXY))
    for p, s, w in zip(T, "XYZ", POS):
        V.point(c, p, s, pos=w)


def _on(n):
    """A visible point of the great circle with pole n, low on the drawing, for its label."""
    pts = [p for p in circle(n) if V.front(p)]
    return min(pts, key=lambda p: V.P(p)[1])
