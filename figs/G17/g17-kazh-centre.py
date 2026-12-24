"""G17, Chapter 8, fig:kazh-centre.

(a) An orbit of six points under the symmetries of a triangle, with the smallest disc that contains it. (b) Two discs of
radius r round y and z, and the disc round the midpoint m with the radius sqrt(r^2 - |y - z|^2/4). The program checks
that the smaller disc contains the points that lie in both discs.
"""

import math

from mhb.figlib import FULL, figure, tint

T0 = 17
ORBIT = [(math.cos(math.radians(s * T0 + 120 * k)), math.sin(math.radians(s * T0 + 120 * k)))
         for s in (1, -1) for k in range(3)]
assert abs(sum(x for x, _ in ORBIT)) < 1e-12 and abs(sum(y for _, y in ORBIT)) < 1e-12
assert min(math.dist(ORBIT[i], ORBIT[j]) for i in range(6) for j in range(i)) > 0.5
H, R = 0.55, 1.0
SMALL = math.sqrt(R * R - H * H)
for i in range(-60, 61):
    for j in range(-60, 61):
        p = (i / 50, j / 50)
        if math.dist(p, (-H, 0)) <= R and math.dist(p, (H, 0)) <= R:
            assert math.dist(p, (0, 0)) <= SMALL + 1e-12
CUT = math.degrees(math.acos(H / R))
LENS = [(-H + R * math.cos(math.radians(t)), R * math.sin(math.radians(t)))
        for t in [-CUT + 2 * CUT * k / 40 for k in range(41)]]
LENS += [(-x, y) for x, y in reversed(LENS)]
ALT = ("Two panels. On the left six points lie on a dashed circle, in three pairs, and thin lines join them to its "
       "centre z. On the right two circles of the same radius have the centres y and z. The part inside both is "
       "shaded. A smaller circle round the midpoint m contains it and goes through its two corners.")


@figure("g17-kazh-centre", size=(FULL, 2.1), panels=2, alt=ALT)
def centre(a, b):
    a.view(-1.25, 1.25, -1.12, 1.12)
    a.circle((0, 0), 1, color="muted", width=0.7, dash="dashed")
    for p in ORBIT:
        a.path([(0, 0), p], color="light", width=0.6)
    for p in ORBIT:
        a.point(p, r=2.2)
    a.point((0, 0), color="accent", r=2.4)
    a.label((0, 0), "z", pos=60, color="accent", gap=5)
    b.view(-1.65, 1.65, -1.12, 1.12)
    b.path(LENS, color=None, closed=True, fill=tint("accent", 0.8))
    for x, name in ((-H, "y"), (H, "z")):
        b.circle((x, 0), R, color="ink", width=0.7)
        b.point((x, 0), r=1.9)
        b.label((x, 0), name, pos="below", gap=4)
    b.circle((0, 0), SMALL, color="accent", width=1.3)
    b.point((0, 0), color="accent", r=2.2)
    b.label((0, 0), "m", pos="below", color="accent", gap=4)
