"""G12, Chapter 11, fig:ncss-iwasawa.

The orbits of K, A and N in the upper half-plane, with the direction of the motion.

The program computes the orbits with matrices and checks that they are the drawn circles, half lines and lines.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def act(g, z):
    return (g[0][0] * z + g[0][1]) / (g[1][0] * z + g[1][1])


def k(t):
    return ((math.cos(t), -math.sin(t)), (math.sin(t), math.cos(t)))


def dist(z, w):
    return math.acosh(1 + abs(z - w) ** 2 / (2 * z.imag * w.imag))


X, TOP = 2.2, 3.0
RADII = (0.5, 0.8, 1.1)
for r in RADII:
    for t in np.linspace(0, 3, 13):
        z = act(k(t), 1j * math.exp(r))
        assert math.isclose(dist(z, 1j), r) and math.isclose(abs(z - 1j * math.cosh(r)), math.sinh(r))
    assert act(k(0.1), 1j * math.exp(r)).real > 0        # at the top the motion goes to the right
z = complex(0.7, 0.4)
assert abs(act(((2, 0), (0, 0.5)), z) - 4 * z) < 1e-12 and act(((1, 0.3), (0, 1)), z) == z + 0.3
ALT = ("Three pictures of the upper half-plane. The first has circles round the point i, which is not their center. The "
       "second has half lines from 0. The third has horizontal lines. Arrows show the motion: clockwise, away from 0, and "
       "to the right.")


@figure("g12-ncss-iwasawa", size=(FULL, 1.75), panels=3, alt=ALT)
def picture(a, b, c):
    for x in (a, b, c):
        x.path([(-X, 0), (X, 0)], color="ink", width=0.8)
    for r in RADII:
        m, s = math.cosh(r), math.sinh(r)
        a.circle((0, m), s, color="accent", width=1.0)
        a.arrow((-0.03, m + s), (0.12, m + s), color="accent", width=1.0)
    for d in range(15, 180, 30):
        u = complex(math.cos(math.radians(d)), math.sin(math.radians(d)))
        r = min(X / abs(u.real), TOP / u.imag)
        b.path([(0, 0), (r * u.real, r * u.imag)], color="accent", width=1.0)
        b.arrow((1.45 * u.real, 1.45 * u.imag), (1.7 * u.real, 1.7 * u.imag), color="accent", width=1.0)
    b.point((0, 0), color="ink", hollow=True, r=1.8)
    b.label((0, 0), "0", pos="below", gap=4)
    for y in (0.5, 1.0, 1.5, 2.0, 2.5):
        c.path([(-X, y), (X, y)], color="accent", width=1.0)
        c.arrow((0.9, y), (1.15, y), color="accent", width=1.0)
    for x in (a, c):
        x.point((0, 1), color="ink", r=2.0)
        x.label((0, 1), "i", pos="right" if x is a else "below", gap=3)
    a.caption, b.caption, c.caption = "$K$", "$A$", "$N$"
