"""N2, Chapter 16, fig:df-closed-not-exact.

The angle form d theta on the plane without the origin, drawn as the 16 rays theta = 2 pi j / 16, j = 0, ..., 15, from
a small hollow circle at the origin. The unit circle is drawn with an arrow in the counterclockwise direction; it
crosses each ray once. The ray theta = pi is dashed: a function theta with the differential d theta would jump by
2 pi across it.

The method: plain drawing in the plane. The program integrates d theta = (x dy - y dx) / (x^2 + y^2) around the unit
circle by the midpoint rule and checks that the result is 2 pi, and checks that the 16 ray angles each meet the circle
once, so the circle crosses 16 lines.
"""

import math

from mhb.figlib import figure

N = 2000
S = 0.0
for k in range(N):
    t = 2 * math.pi * (k + 0.5) / N
    x, y = math.cos(t), math.sin(t)
    dx, dy = -math.sin(t), math.cos(t)
    S += (x * dy - y * dx) / (x * x + y * y) * 2 * math.pi / N
assert abs(S - 2 * math.pi) < 1e-9
RAYS = [2 * math.pi * j / 16 for j in range(16)]
assert len({round(math.cos(a), 9) + 10 * round(math.sin(a), 9) for a in RAYS}) == 16
R = 1.9
ALT = ("Sixteen rays from the origin at equal angles, drawn in grey, with a small hollow circle at the origin. The "
       "unit circle, drawn in colour with an arrow pointing counterclockwise, crosses each ray once. The ray along "
       "the negative x axis is dashed.")


@figure("n2-closed-not-exact", size=(2.6, 2.6), alt=ALT)
def closed_not_exact(c):
    for a in RAYS:
        p = (0.12 * math.cos(a), 0.12 * math.sin(a))
        q = (R * math.cos(a), R * math.sin(a))
        if abs(a - math.pi) < 1e-9:
            c.segment(p, q, color="ink", width=0.8, dash="dashed")
        else:
            c.segment(p, q, color="muted", width=0.5)
    c.circle((0, 0), 1.0, color="accent", width=1.2)
    c.arc((0, 0), 1.0, 40, 50, color="accent", width=1.2, arrow="->")
    c.point((0, 0), hollow=True, r=2.2)
    c.label((math.cos(math.radians(45)), math.sin(math.radians(45))), r"\int d\theta = 2\pi", pos="above right",
            color="accent", halo=True)
    c.label((-R, 0), r"\text{jump}", pos="above right", size="small")
