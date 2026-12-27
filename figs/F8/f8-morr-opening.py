"""F8, Chapter 10, fig:morr-opening. A point, a curve with some of its points, and a plane with disjoint curves.

The program checks that the marked points lie on y = x^2 and are different, and that no two of the drawn curves
y = x^2 + c have a common point: at each x the difference of the two values is the difference of the two numbers c.
"""

from mhb.figlib import FULL, figure, tint

XS = [-1.2, -0.8, -0.4, 0.0, 0.4, 0.8, 1.2]
PTS = [(x, x * x) for x in XS]
assert len(set(PTS)) == len(XS)
CS = [-0.9, -0.3, 0.3, 0.9, 1.5]
assert min(CS) > -1.0
GRID = [k / 50 for k in range(-65, 66)]
for i, c0 in enumerate(CS):
    for c1 in CS[i + 1:]:
        assert all(abs((x * x + c1) - (x * x + c0) - (c1 - c0)) < 1e-12 for x in GRID) and c1 > c0

LO, HI, W = -1.0, 2.0, 1.55

ALT = ("Three panels. Left: one dot. Middle: a parabola with seven dots on it. Right: a shaded square, the plane, "
       "with five parabolas of the same shape above each other that do not meet.")


@figure("f8-morr-opening", size=(FULL * 0.95, 1.95), panels=3, alt=ALT)
def opening(p, q, r):
    for c in (p, q, r):
        for corner in ((-W, LO), (W, HI)):       # the three panels keep the same size
            c.point(corner, r=0.1, color="white")
    p.point((0, 0.5), r=2.6, color="accent")
    p.caption = "a point"

    q.curve([(x, x * x) for x in GRID], color="muted", width=1.0)
    for d in PTS:
        q.point(d, r=2.2, color="accent")
    q.caption = "a curve, many points"

    r.polygon([(-W, LO), (W, LO), (W, HI), (-W, HI)], fill=tint("accent", 0.9), color="muted", width=0.5)
    for k in CS:
        pts = [(x, x * x + k) for x in GRID if LO <= x * x + k <= HI]
        r.curve(pts, color="accent", width=1.1)
    r.caption = "a plane, many curves"
