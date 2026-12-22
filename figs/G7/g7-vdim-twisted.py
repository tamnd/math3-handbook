"""G7, Chapter 4, fig:vdim-twisted. The quadric cone and a cubic surface that touch along the twisted cubic.

In the chart x = 1 the cone xz = y^2 is z = y^2, and the cubic surface x w^2 - 2yzw + z^3 = 0 has the parametrization
z = y^2 - s^2, w = z (y + s). The program checks this, and that on the cone the cubic form is the square (w - y^3)^2.
"""

import numpy as np

from mhb.figlib import WIDE, figure
from mhb.figlib.tikz import tint

rng = np.random.default_rng(3)
y, s, w = rng.uniform(-2, 2, (3, 200))
cubic = lambda y, z, w: w * w - 2 * y * z * w + z**3
z = y * y - s * s
assert np.allclose(cubic(y, z, z * (y + s)), 0) and np.allclose(cubic(y, y * y, w), (w - y**3)**2)

T = np.linspace(-1, 1, 81)
CURVE = np.column_stack([T, T**2, T**3])

ALT = ("Two surfaces in space, a bent sheet in grey and a second one in the colour of the chapter. They touch along a curve that is "
       "drawn thick.")


def cells(f, us, vs, name):
    """The triangles of a parametrized surface, each with the name of the surface."""
    out = []
    for u0, u1 in zip(us, us[1:]):
        for v0, v1 in zip(vs, vs[1:]):
            p, q, r, t = f(u0, v0), f(u1, v0), f(u1, v1), f(u0, v1)
            out += [((p, q, r), name), ((p, r, t), name)]
    return out


def place(y, z, w):
    """The point in the picture: the axes get different scales, so that the curve stays in view."""
    return 1.7 * y, 0.55 * z, 1.1 * w


@figure("g7-vdim-twisted", size=(WIDE * 0.62, 2.5), view=(-72, 14), alt=ALT)
def twisted(c):
    ys = np.linspace(-1, 1, 25)
    cone = cells(lambda y, h: place(y, y * y, y**3 + h), ys, np.linspace(-0.55, 0.55, 5), "muted")
    touch = cells(lambda y, s: place(y, y * y - s * s, (y * y - s * s) * (y + s)), ys, np.linspace(-0.55, 0.55, 23),
                  "accent")
    # the eye is on the side z < y^2 of the cone, where the whole cubic surface lies: so the cone comes first
    assert all(np.dot(np.cross([1.7, 1.1 * y, 0], [0, 0, 1]), c.camera.eye) > 0 for y in ys)
    for part, k in ((cone, 0.7), (touch, 0.6)):
        for q, name in sorted(part, key=lambda q: np.mean(q[0], axis=0) @ c.camera.eye):
            c.region(q, color=name, k=k, edge=tint(name, k - 0.08), width=0.2)
    c.curve([place(*p) for p in CURVE], color="ink", width=1.4)
    c.label(place(0, 0, 0.55), "x z = y^2", pos="above", gap=6)
    c.label(place(0.55, 0.3, 0.17), "C", pos="above left", gap=5)
