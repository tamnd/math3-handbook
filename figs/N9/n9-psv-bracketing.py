"""N9, Chapter 7, fig:psv-bracketing. Squares inside a plane region and squares that also meet its boundary.

The region has the boundary r = 0.86 + 0.13 cos(2 t + 0.6) + 0.09 cos(3 t). A square meets the boundary when one of
many close points of the curve lies in it. The program asserts p a^2 < |U| < q a^2 and that the light area falls.
"""

import math

from mhb.figlib import FULL, figure


def radius(t):
    return 0.86 + 0.13 * math.cos(2 * t + 0.6) + 0.09 * math.cos(3 * t)


def curve(n):
    return [(radius(t) * math.cos(t), radius(t) * math.sin(t)) for t in (2 * math.pi * i / n for i in range(n))]


FINE = curve(40000)
AREA = 0.5 * sum(p[0] * q[1] - p[1] * q[0] for p, q in zip(FINE, FINE[1:] + FINE[:1]))
assert abs(AREA - math.pi * (0.86 ** 2 + (0.13 ** 2 + 0.09 ** 2) / 2)) < 1e-6


def squares(a):
    """The lower left corners (as integers) of the squares inside and of those that meet the boundary."""
    light = {(math.floor(x / a), math.floor(y / a)) for x, y in FINE}
    dark, n = set(), int(2 / a)
    for i in range(-n, n):
        for j in range(-n, n):
            x, y = (i + 0.5) * a, (j + 0.5) * a
            if (i, j) not in light and math.hypot(x, y) < radius(math.atan2(y, x)):
                dark.add((i, j))
    return dark, light


FAMILY = {a: squares(a) for a in (0.25, 0.125)}
for a, (dark, light) in FAMILY.items():
    assert len(dark) * a * a < AREA < (len(dark) + len(light)) * a * a
assert len(FAMILY[0.125][1]) * 0.125 ** 2 < 0.6 * len(FAMILY[0.25][1]) * 0.25 ** 2

ALT = ("Two panels with the same rounded region. In the first, large squares cover it: dark ones inside, and a ring of "
       "light ones along the boundary. In the second the squares have half the side; there are many more dark ones, "
       "and the light ring is about half as wide.")


@figure("n9-psv-bracketing", size=(FULL * 0.95, 2.3), panels=2, share=True, aspect="equal", alt=ALT)
def draw(p, q):
    for c, a in ((p, 0.25), (q, 0.125)):
        dark, light = FAMILY[a]
        for cells, k in ((light, 0.88), (dark, 0.55)):
            for i, j in sorted(cells):
                c.region([(i * a, j * a), (i * a + a, j * a), (i * a + a, j * a + a), (i * a, j * a + a)],
                         color="accent", k=k, edge="muted", width=0.35)
        c.path(curve(240), color="ink", width=1.1, closed=True)
