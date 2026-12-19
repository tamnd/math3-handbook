"""N6, Chapter 11, fig:cvar-polar. The polar grid, with a cell and the sector that is its image.

Left: the rectangle [0, 3] x [0, pi/2] of the (r, theta) plane with the grid of step 0.5 in r and pi/12 in theta,
and the cell W = [2, 2.5] x [pi/4, pi/3] shaded, of area 0.5 * pi/12, about 0.131. Right: its image under
P(r, theta) = (r cos theta, r sin theta), a quarter disc with the polar grid, and the sector P(W) shaded. The area of
P(W) is (2.5^2 - 2^2) / 2 * pi/12 = 2.25 * 0.5 * pi/12, about 0.295: the cell area times the mid radius 2.25.

The program checks the sector area by counting the points of a fine grid.
"""

import math

from mhb.figlib import FULL, figure

r0, r1, t0, t1 = 2.0, 2.5, math.pi / 4, math.pi / 3
sector = (r1 ** 2 - r0 ** 2) / 2 * (t1 - t0)
assert abs(sector - 2.25 * 0.5 * math.pi / 12) < 1e-12 and abs(sector - 0.2945) < 1e-4
n, cnt = 1500, 0
for i in range(n):
    for j in range(n):
        x, y = 2.5 * (i + 0.5) / n, 2.5 * (j + 0.5) / n
        rr, tt = math.hypot(x, y), math.atan2(y, x)
        cnt += r0 <= rr <= r1 and t0 <= tt <= t1
assert abs(cnt * (2.5 / n) ** 2 - sector) < 2e-3

ALT = ("Two panels. Left: a rectangle in the plane of r and theta, divided into a grid, with one cell shaded. "
       "Right: a quarter disc divided by circles and rays into curved cells, with the image of the shaded cell "
       "shaded, a piece of a ring.")


@figure("n6-cvar-polar", size=(FULL, 2.1), panels=2, share=False, ratios=(1.0, 1.0), alt=ALT)
def polar(a, b):
    a.aspect = "auto"
    a.axes(0, 3, 0, math.pi / 2, xlabel="r", ylabel=r"\theta", xticks=[1, 2, 3], yticks=[math.pi / 4, math.pi / 2],
           yticklabels=[r"\pi/4", r"\pi/2"], over=0.2)
    a.region([(r0, t0), (r1, t0), (r1, t1), (r0, t1)], color="accent", k=0.5, edge="accent")
    for k in range(1, 7):
        a.segment((0.5 * k, 0), (0.5 * k, math.pi / 2), color="muted", width=0.5)
        a.segment((0, math.pi / 12 * k), (3, math.pi / 12 * k), color="muted", width=0.5)
    a.caption = r"cells in the $(r, \theta)$ plane"
    b.axes(0, 3, 0, 3, xlabel="x", ylabel="y", xticks=[1, 2, 3], yticks=[1, 2, 3], over=0.2)
    ts = [t0 + (t1 - t0) * k / 30 for k in range(31)]
    b.region([(r0 * math.cos(t), r0 * math.sin(t)) for t in ts]
             + [(r1 * math.cos(t), r1 * math.sin(t)) for t in reversed(ts)], color="accent", k=0.5, edge="accent")
    for k in range(1, 7):
        b.arc((0, 0), 0.5 * k, 0, 90, color="muted", width=0.5)
        t = math.pi / 12 * k
        b.segment((0, 0), (3 * math.cos(t), 3 * math.sin(t)), color="muted", width=0.5)
    b.caption = r"their images, sectors of rings"
