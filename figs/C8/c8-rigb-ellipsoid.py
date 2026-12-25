"""C8, Chapter 6, fig:rigb-ellipsoid. A box and its inertia ellipsoid.

The box has the sides 1.6, 1, 0.5 along the axes. By eq:rigb-box the moments are m/12 times 1.25, 2.81, 3.56. The
ellipsoid I w . w = 1 has the half axes 1/sqrt(I_k). They are drawn with one common factor, chosen so that the corners of
the box lie on the ellipsoid scaled by 1/1.06. The program asserts the moments, the order of the half axes, and that the
box lies inside the drawn ellipsoid.
"""

import math

import numpy as np
from rigbkit import Scene, grid, visible_runs

from mhb.figlib import figure, style

SIDES = np.array([1.6, 1.0, 0.5])
I = np.array([SIDES[1] ** 2 + SIDES[2] ** 2, SIDES[2] ** 2 + SIDES[0] ** 2, SIDES[0] ** 2 + SIDES[1] ** 2])
assert np.allclose(I, (1.25, 2.81, 3.56))
AX = 1 / np.sqrt(I)
AX *= 1.06 * math.sqrt(sum((SIDES / 2 / AX) ** 2))
assert AX[0] > AX[1] > AX[2] and sum((SIDES / 2 / AX) ** 2) < 1

ALT = ("A solid box inside a translucent ellipsoid with the same center. The longest axis of the ellipsoid is along the "
       "longest side of the box, and the shortest one along the shortest side. Thin arrows mark the three axes.")


def ell(u, v):
    return AX * np.array([math.sin(v), math.cos(v) * math.cos(u), math.cos(v) * math.sin(u)])


@figure("c8-rigb-ellipsoid", size=(4.0, 2.6), view=(52, 24), alt=ALT)
def ellipsoid(c):
    s = Scene(c)
    for k in range(3):
        i, j = (k + 1) % 3, (k + 2) % 3
        for sign in (1, -1):
            n = sign * np.eye(3)[k]
            if n @ c.camera.eye <= 0:
                continue
            q = [n * SIDES[k] / 2 + a * SIDES[i] / 2 * np.eye(3)[i] + b * SIDES[j] / 2 * np.eye(3)[j]
                 for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
            s.items.append((0.0, "face", (np.array(q), {0: "accent!45!white", 1: "accent!35!white",
                                                         2: "accent!22!white"}[k], "accent", 0.9, None)))
    P = grid(ell, 0, 2 * math.pi, -math.pi / 2, math.pi / 2, 48, 32)
    s.surface(P, color="ink", edge=None, width=0, k=(0.75, 0.95), opacity=0.35)
    s.draw()
    for u in np.linspace(0, math.pi, 7)[:-1]:
        ring = [ell(u, v) for v in np.linspace(0, 2 * math.pi, 361)]
        wire(c, ring)
    for v in np.linspace(-math.pi / 2, math.pi / 2, 9)[1:-1]:
        wire(c, [ell(u, v) for u in np.linspace(0, 2 * math.pi, 361)])
    m = c.camera.eye / AX
    a = np.cross(m, [0.0, 0.0, 1.0])
    a /= np.linalg.norm(a)
    b = np.cross(m, a) / np.linalg.norm(m)
    rim = [AX * (math.cos(t) * a + math.sin(t) * b) for t in np.linspace(0, 2 * math.pi, 181)[:-1]]
    assert max(abs((p / AX ** 2) @ c.camera.eye) for p in rim) < 1e-12
    c.path(rim, color="muted", width=style.VECTOR, closed=True)
    for k, pos in enumerate(("left", "below right", "above")):
        e = np.eye(3)[k]
        tip = (AX[k] + (0.35, 0.95, 0.35)[k]) * e
        c.arrow(AX[k] * e, tip, color="ink", width=style.VECTOR)
        c.label(tip, rf"\mathbf{{e}}_{k + 1}", pos=pos, gap=3)


def wire(c, pts):
    """The front part of a curve on the ellipsoid: the normal at p is p / AX^2."""
    for piece, seen in visible_runs(pts, lambda p: (p / AX ** 2) @ c.camera.eye > 0):
        if seen and len(piece) > 1:
            c.path(piece, color="muted", width=0.25)
