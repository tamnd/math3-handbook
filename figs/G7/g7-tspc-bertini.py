"""G7, Chapter 5, fig:tspc-bertini. Two plane sections of the quadric x^2 + y^2 - z^2 = 1.

The program checks that the points of the curves lie on the quadric and on the plane, that the first plane is tangent
nowhere, and that the second is the tangent plane at p. A plane n.x = d is tangent if n1^2 + n2^2 - n3^2 = d^2.
"""

import numpy as np

from mhb.figlib import WIDE, figure, style, tint
from mhb.figlib.space import split_polygon

AZ, EL, H = -60, 18, 1.15
q = lambda x: x[..., 0]**2 + x[..., 1]**2 - x[..., 2]**2
grad = lambda x: 2 * x * np.array([1, 1, -1])
form = lambda n: n[0]**2 + n[1]**2 - n[2]**2
A0 = np.radians(AZ + 25)
E1, E2, UP = np.array([np.cos(A0), np.sin(A0), 0]), np.array([-np.sin(A0), np.cos(A0), 0]), np.array([0, 0, 1.0])

SLOPE, SHIFT = 0.45, 0.12                                        # the plane z = SLOPE (x . E2) + SHIFT
n1, d1 = UP - SLOPE * E2, SHIFT
assert abs(form(n1) - d1**2) > 0.5
a = np.linspace(0, 2 * np.pi, 161)
r = []
for t in a:                                                      # the point in the direction t from the axis
    d = np.cos(t) * E1 + np.sin(t) * E2
    m = SLOPE * np.sin(t)
    roots = np.roots([1 - m * m, -2 * m * SHIFT, -SHIFT**2 - 1])
    x = max(roots) * d + (m * max(roots) + SHIFT) * UP
    r.append(x)
CONIC = np.array(r)
assert np.allclose(q(CONIC), 1) and np.allclose(CONIC @ n1, d1) and abs(CONIC[:, 2]).max() < H
assert abs(form(E1) - 1) < 1e-12                                 # the plane x . E1 = 1 is tangent, at p = E1
s = np.linspace(-H, H, 81)[:, None]
LINES = [E1 + s * (E2 + UP), E1 + s * (E2 - UP)]
for pts in LINES:
    assert np.allclose(q(pts), 1) and np.allclose(pts @ E1, 1)

ALT = ("Two pictures of a surface with the form of a cooling tower. Left: a sloping plane cuts it in an oval. Right: an upright "
       "plane touches it at a point p and cuts it in two straight lines that cross at p.")


def scene(c, n, d, patch):
    """Draw the quadric and the patch of the plane n.x = d, from the back to the front."""
    e = c.camera.eye / np.linalg.norm(c.camera.eye)
    z = np.linspace(-H, H, 11)
    t = np.linspace(0, 2 * np.pi, 49)
    at = lambda z, t: (np.sqrt(1 + z * z) * np.cos(t), np.sqrt(1 + z * z) * np.sin(t), z)
    sides = ([], [])
    for z0, z1 in zip(z, z[1:]):
        for t0, t1 in zip(t, t[1:]):
            quad = np.array([at(z0, t0), at(z0, t1), at(z1, t1), at(z1, t0)])
            inner = grad(quad.mean(axis=0)) @ e < 0
            for part in split_polygon(quad, n, d):
                if part is not None and len(part) > 2:
                    front = (np.mean(part, axis=0) @ n - d) * (n @ e) > 0
                    sides[int(front)].append((np.mean(part, axis=0) @ e, inner, part))
    for k, side in enumerate(sides):
        for _, inner, part in sorted(side, key=lambda x: x[0]):
            shade = 0.7 if inner else 0.8
            c.path(part, fill=tint("accent", shade), color=tint("accent", shade - 0.08), width=0.2, closed=True)
        if k == 0:
            c.path(patch, fill=tint("muted", 0.82), color="muted", width=style.CONSTR, closed=True, opacity=0.85)


def curve(c, pts):
    """Draw a curve on the quadric. A part that the surface hides is dashed."""
    e = c.camera.eye / np.linalg.norm(c.camera.eye)
    b = pts[:, 0] * e[0] + pts[:, 1] * e[1] - pts[:, 2] * e[2]
    t = -2 * b / form(e)
    hidden = (t > 1e-6) & (abs(pts[:, 2] + t * e[2]) <= H)
    cut = [0] + [i for i in range(1, len(pts)) if hidden[i] != hidden[i - 1]] + [len(pts) - 1]
    for i, j in zip(cut, cut[1:]):
        h = hidden[(i + j) // 2]
        c.path(pts[i:j + 1], color="ink", width=0.7 if h else style.CURVE, dash="dashed" if h else "solid")


@figure("g7-tspc-bertini", size=(WIDE * 0.95, 2.5), panels=2, view=(AZ, EL), alt=ALT)
def bertini(left, right):
    g = lambda x, y: x * E1 + y * E2 + (SLOPE * y + SHIFT) * UP
    scene(left, n1, d1, [g(-1.7, -1.7), g(1.7, -1.7), g(1.7, 1.7), g(-1.7, 1.7)])
    curve(left, CONIC)
    left.label(g(1.7, 1.7), "H", pos="right", gap=3)
    g = lambda y, z: E1 + y * E2 + z * UP
    scene(right, E1, 1.0, [g(-1.3, -1.3), g(1.3, -1.3), g(1.3, 1.3), g(-1.3, 1.3)])
    for pts in LINES:
        curve(right, pts)
    right.point(E1, color="ink")
    right.label(E1, "p", pos="right", gap=6)
    right.label(g(1.3, 1.3), "H", pos="right", gap=3)
