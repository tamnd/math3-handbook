"""G12, Chapter 7, fig:pewe-opening.

The marked point of a ball after 1, 2 and 4 turns by 90 degrees about random axes, 400 samples each, seen from a height
of 14 degrees. Dots on the back side are light.

The program checks that no point is in the lower half after one turn, and that the mean height after n turns is near
(1/3)^n, in 200000 samples.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

rng = np.random.default_rng(7)


def cloud(n, size):
    """The north pole after n turns by 90 degrees: v -> <a, v> a + a x v."""
    v = np.tile([0.0, 0.0, 1.0], (size, 1))
    for _ in range(n):
        a = rng.standard_normal((size, 3))
        a /= np.linalg.norm(a, axis=1)[:, None]
        v = (a * v).sum(axis=1)[:, None] * a + np.cross(a, v)
    return v


for n in (1, 2, 4):
    p = cloud(n, 200000)
    assert np.allclose(np.linalg.norm(p, axis=1), 1)
    assert abs(p[:, 2].mean() - 3.0 ** -n) < 0.006
    assert n > 1 or p[:, 2].min() > -1e-9
    assert n == 1 or p[:, 2].min() < -0.9
E = math.radians(14)
RIGHT, UP, EYE = np.array([0, 1, 0]), np.array([-math.sin(E), 0, math.cos(E)]), np.array([math.cos(E), 0, math.sin(E)])
CLOUDS = [cloud(n, 400) for n in (1, 2, 4)]
ALT = ("Three balls with 400 dots each. On the first ball all dots are in the upper half. On the second ball some dots are "
       "in the lower half. On the third ball the dots are spread evenly.")


def flat(p):
    return (float(p @ RIGHT), float(p @ UP))


@figure("g12-pewe-opening", size=(FULL, 1.95), panels=3, alt=ALT)
def picture(a, b, d):
    for c, pts, name in zip((a, b, d), CLOUDS, ("after 1 turn", "after 2 turns", "after 4 turns")):
        c.circle((0, 0), 1, color="ink", width=1.0)
        t = np.linspace(-math.pi / 2, math.pi / 2, 60)
        c.path([flat(np.array([math.cos(s), math.sin(s), 0])) for s in t], color="ink", width=0.7)
        c.path([flat(np.array([-math.cos(s), math.sin(s), 0])) for s in t], color="muted", width=0.5, dash="dashed")
        for p in pts[np.argsort(pts @ EYE)]:
            c.point(flat(p), color="accent" if p @ EYE > 0 else "light", r=0.7)
        c.caption = name
