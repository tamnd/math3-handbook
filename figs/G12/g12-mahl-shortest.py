"""G12, Chapter 12, fig:mahl-shortest.

The level lines ell = 1, 0.9, 0.8, 0.7, 0.6 of the length of a shortest vector on the modular domain. With the shape
x + iy the length is y^(-1/2), so the lines are horizontal.

The program checks this length by a search over small vectors, the maximum 1.0746 at the corners, and the shares
3 r^2/pi, which are areas on the domain divided by pi/3.
"""

import math

from mhb.figlib import FULL, figure, tint

H = math.sqrt(3) / 2


def ell(x, y):
    return min(abs(complex(m + k * x, k * y)) for m in range(-3, 4) for k in range(-3, 4) if m or k) / math.sqrt(y)


for i in range(21):
    x = -0.5 + i / 20
    for j in range(20):
        y = math.sqrt(1 - x * x) + j / 7
        assert math.isclose(ell(x, y), y ** -0.5)
assert abs(ell(0.5, H) - 1.0746) < 5e-5
LEVELS = (1, 0.9, 0.8, 0.7, 0.6)
SHARE = [3 * r * r / math.pi for r in LEVELS]
for r, s in zip(LEVELS, SHARE):
    n = 20000
    area = sum(1 / (r ** -2 + (i + 0.5) * 0.002) ** 2 * 0.002 for i in range(200000))
    assert abs(area * 3 / math.pi - s) < 1e-2
TOP = 3.15
ALT = ("The modular domain with five horizontal lines at the heights 1 to 2.8. They have the levels 1, 0.9, 0.8, 0.7 and 0.6 "
       "at the left. At the right are the percentages 95.5, 77.3, 61.1, 46.8 and 34.4.")


@figure("g12-mahl-shortest", size=(0.78 * FULL, 3.2), alt=ALT)
def picture(c):
    arc = [(-0.5 + i / 60, math.sqrt(1 - (-0.5 + i / 60) ** 2)) for i in range(61)]
    c.polygon([(-0.5, TOP)] + arc + [(0.5, TOP)], fill=tint("accent", 0.9), color="accent", width=0.0, layer=0)
    ys = [r ** -2 for r in LEVELS] + [TOP]
    for i in range(5):
        c.polygon([(-0.5, ys[i]), (0.5, ys[i]), (0.5, ys[i + 1]), (-0.5, ys[i + 1])],
                  fill=tint("accent", 0.8 - 0.1 * i), color="accent", width=0.0, layer=1)
    c.path(arc, color="ink", width=1.2, layer=3)
    for s in (-0.5, 0.5):
        c.path([(s, H), (s, TOP)], color="ink", width=1.2, layer=3)
        c.point((s, H), color="ink", r=2.0)
    for r, y, s in zip(LEVELS, ys, SHARE):
        c.path([(-0.5, y), (0.5, y)], color="accent", width=1.2, layer=2)
        c.label((-0.5, y), rf"\ell = {r}", pos="left", gap=5, size="footnotesize")
        c.label((0.5, y), rf"{100 * s:.1f}\%", pos="right", gap=5, size="footnotesize")
    c.label((0.5, H), "1.0746", pos="below right", gap=4, size="footnotesize")
    c.label((-0.5, H), r"\tau = -\frac12 + \frac{\sqrt3}2i", pos="below left", gap=4, box=(2.0, 0.6), size="footnotesize")
