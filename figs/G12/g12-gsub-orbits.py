"""G12, Chapter 3, fig:gsub-orbits.

The level sets x^2 + y^2 - z^2 = c in the Lie algebra of SL(2, R), for c = 0, c > 0 and c < 0.

The program checks with random matrices g that g X g^{-1} stays on the level set, and that for c < 0 the sign of z stays
the same.
"""

import math

import numpy as np

from g12glieakit import Scene
from mhb.figlib import FULL, figure

rng = np.random.default_rng(3)


def mat(x, y, z):
    return np.array([[x, y + z], [y - z, -x]])


for _ in range(200):
    g = rng.normal(size=(2, 2))
    if np.linalg.det(g) < 0:
        g = g[::-1]
    g /= math.sqrt(np.linalg.det(g))
    x, y, z = rng.normal(size=3)
    m = g @ mat(x, y, z) @ np.linalg.inv(g)
    x1, y1, z1 = m[0, 0], (m[0, 1] + m[1, 0]) / 2, (m[0, 1] - m[1, 0]) / 2
    c = x * x + y * y - z * z
    assert np.allclose(m, mat(x1, y1, z1), atol=1e-6 * (1 + abs(m).max()))
    assert abs(x1 * x1 + y1 * y1 - z1 * z1 - c) < 1e-6 * (1 + abs(m).max() ** 2)
    if c < 0:
        assert z * z1 > 0
C, TOP = 0.35, 1.3
ang = np.linspace(0, 2 * math.pi, 37)
ALT = ("Three surfaces of revolution about a vertical axis. The first is a double cone with a marked point at its tip. The "
       "second is a surface with a waist. The third consists of two separate bowls, one above the other.")


@figure("g12-gsub-orbits", size=(FULL, 2.4), panels=3, view=(-60, 17), alt=ALT)
def orbits(a, b, c):
    zs = np.linspace(0, TOP, 8)
    s = Scene(a)
    for sign in (1, -1):
        s.surface(lambda z, t: (z * math.cos(t), z * math.sin(t), sign * z), zs, ang, "accent")
    s.draw()
    a.point((0, 0, 0), r=2.0)
    s = Scene(b)
    s.surface(lambda z, t: (math.sqrt(z * z + C) * math.cos(t), math.sqrt(z * z + C) * math.sin(t), z),
              np.linspace(-TOP, TOP, 13), ang, "accent")
    s.draw()
    s = Scene(c)
    rs = np.linspace(0, math.sqrt(TOP * TOP - C), 7)
    for sign in (1, -1):
        s.surface(lambda q, t: (q * math.cos(t), q * math.sin(t), sign * math.sqrt(q * q + C)), rs, ang, "accent")
    s.draw()
    for ax in (a, b, c):
        ax.path([(0, 0, TOP + 0.05), (0, 0, TOP + 0.55)], color="ink", width=0.6, arrow="->")
        ax.label((0, 0, TOP + 0.55), "z", pos="right", gap=4)
    a.caption, b.caption, c.caption = "$c = 0$", "$c > 0$", "$c < 0$"
