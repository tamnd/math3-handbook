"""G12, Chapter 6, fig:sutw-cube.

The harmonic polynomial h = x^4 + y^4 + z^4 - (3/5)(x^2 + y^2 + z^2)^2 on the sphere, shaded where it is positive, and
the surface with the distance 1 + h from the center.

The program checks that h is harmonic, that the 24 rotations of the cube keep it, and its values 2/5, -1/10 and -4/15 in
the directions of the faces, edges and corners.
"""

import itertools
import math

import numpy as np

from _sutw import Eye, signs
from mhb.figlib import FULL, figure, tint


def h(v):
    x, y, z = v
    return x**4 + y**4 + z**4 - 0.6 * (x * x + y * y + z * z) ** 2


P = np.random.default_rng(4).uniform(-1, 1, (3, 50))
# the second difference with the error of the fourth order is exact for the degree 4
lap = sum((-h(P + 2 * e[:, None]) + 16 * h(P + e[:, None]) - 30 * h(P) + 16 * h(P - e[:, None]) - h(P - 2 * e[:, None])) / 12
          for e in np.eye(3))
assert np.abs(lap).max() < 1e-10
count = 0
for p in itertools.permutations(range(3)):
    for s in itertools.product((1, -1), repeat=3):
        R = np.diag(s) @ np.eye(3)[list(p)]
        if np.linalg.det(R) > 0:
            count += 1
            assert np.allclose(h(R @ P), h(P))
assert count == 24
for d, want in (((1, 0, 0), 0.4), ((1, 1, 0), -0.1), ((1, 1, 1), -4 / 15)):
    assert abs(h(np.array(d) / math.sqrt(sum(d))) - want) < 1e-12
N = 14
ALT = ("Left: a sphere with a shaded round region about each of the three visible axis directions. Right: a rounded body "
       "with six bumps in the same directions.")


def surface(eye):
    """The faces of the surface that look to the eye, from back to front: page points and brightness."""
    g = np.tan(np.linspace(-math.pi / 4, math.pi / 4, N + 1))
    light = eye.eye + 0.5 * eye.up - 0.6 * eye.right
    light /= np.linalg.norm(light)
    out = []
    for k in range(3):
        for s in (1, -1):
            v = np.zeros((N + 1, N + 1, 3))
            v[..., k] = s
            v[..., (k + 1) % 3], v[..., (k + 2) % 3] = np.meshgrid(s * g, g, indexing="ij")
            v /= np.linalg.norm(v, axis=2)[..., None]
            v *= (1 + h(np.moveaxis(v, -1, 0)))[..., None]
            for i in range(N):
                for j in range(N):
                    q = v[[i, i + 1, i + 1, i], [j, j, j + 1, j + 1]]
                    n = np.cross(q[2] - q[0], q[3] - q[1])
                    n /= np.linalg.norm(n)
                    assert n @ q.mean(axis=0) > 0
                    if n @ eye.eye > 0:
                        out.append((q.mean(axis=0) @ eye.eye, eye.page(q), max(0.0, n @ light)))
    return sorted(out, key=lambda x: x[0])


@figure("g12-sutw-cube", size=(0.85 * FULL, 2.4), alt=ALT)
def picture(c):
    eye = Eye(30, 24)
    signs(c, h, eye, (0, 0), n=80)
    for k, name in enumerate("xyz"):
        e = np.eye(3)[k]
        a, b = eye.page(e), eye.page((1.75 if k == 0 else 1.4) * e)
        c.path([a, b], color="ink", width=0.7, arrow="->")
        c.point(a, r=1.2)
        c.label(b, name, pos=("below left", "right", "above")[k], gap=1.5)
    o = np.array([3.5, 0.0])
    for _, q, b in surface(eye):
        col = tint("accent", 0.95 - 0.75 * (1 - b))
        c.path(o + q, closed=True, color=col, width=0.3, fill=col, layer=1)
