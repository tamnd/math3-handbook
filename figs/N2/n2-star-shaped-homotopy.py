"""N2, Chapter 16, fig:df-star-shaped-homotopy.

A shaded set in the plane that is star-shaped with respect to the origin but not convex: its boundary in polar form is
r = 1.6 + 0.45 cos(3 theta). Inside it a curve s(u), 0 <= u <= 1, and the cone C(t, u) = t s(u) over it, drawn as a
fan of segments from the origin to points of the curve.

The method: plain drawing in the plane. The program checks that the boundary radius is positive, so the set is
star-shaped with respect to the origin, that the set is not convex (the midpoint of two boundary points lies outside),
and that each point of the curve lies inside the set, so each segment of the fan lies inside it. It also checks the
identity of the caption for k = 2 and omega = dx ^ dy on this curve: the integral of K omega along s equals the
signed area of the cone, by the midpoint rule.
"""

import math

from mhb.figlib import figure


def rad(th):
    return 1.6 + 0.45 * math.cos(3 * th)


def s(u):
    th = -0.5 + 2.2 * u
    r = 0.65 * rad(th) + 0.2 * math.sin(4 * math.pi * u)
    return (r * math.cos(th), r * math.sin(th))


TH = [2 * math.pi * k / 360 for k in range(360)]
assert min(rad(t) for t in TH) > 1.0
B = [(rad(t) * math.cos(t), rad(t) * math.sin(t)) for t in TH]
mid = ((B[30][0] + B[90][0]) / 2, (B[30][1] + B[90][1]) / 2)
assert math.hypot(*mid) > rad(math.atan2(mid[1], mid[0]))
US = [k / 200 for k in range(201)]
for u in US:
    x, y = s(u)
    assert math.hypot(x, y) < rad(math.atan2(y, x))
N, H = 400, 1e-6
lhs = area = 0.0
for k in range(N):
    u = (k + 0.5) / N
    x, y = s(u)
    xp = (s(u + H)[0] - s(u - H)[0]) / (2 * H)
    yp = (s(u + H)[1] - s(u - H)[1]) / (2 * H)
    lhs += 0.5 * (x * yp - y * xp) / N
    for j in range(N):
        t = (j + 0.5) / N
        area += t * (x * yp - y * xp) / N / N
assert abs(lhs - area) < 1e-6
ALT = ("A shaded region shaped like a rounded three-leaf clover around the origin. Inside it a wavy curve s runs from "
       "the lower right to the upper left. Thin segments from the origin to many points of the curve fill a fan, the "
       "cone C over s. The origin is marked 0.")


@figure("n2-star-shaped-homotopy", size=(2.8, 2.6), alt=ALT)
def star_shaped(c):
    c.region(B, color="accent", k=0.88, edge="muted")
    for k in range(0, 201, 8):
        c.segment((0, 0), s(k / 200), color="muted", width=0.35)
    c.curve([s(u) for u in US], color="accent")
    c.point((0, 0), r"0", pos="below left")
    c.label(s(1.0), r"s", pos="above left", color="accent")
    c.label((0.55 * s(0.55)[0], 0.55 * s(0.55)[1]), r"C", pos="center", halo=True)
