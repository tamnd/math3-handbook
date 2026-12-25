"""N3, Chapter 10, fig:asc-peano-solutions.

(a) Solutions of y' = sqrt|y| through (0, 0). For c1 <= 0 <= c2 the function equal to -(t - c1)^2/4 for t <= c1,
to 0 on [c1, c2] and to (t - c2)^2/4 for t >= c2 is a solution. The panel draws the pieces for c1 = 0, -1, -2 and
c2 = 0, 1, 2 in grey, and the solution with c1 = -1 and c2 = 2 in colour.
(b) The Euler polygons with the step 1/16 on [0, 3] from y(0) = 10^(-k) for k = 2, 4, 8, 16, and from y(0) = 0,
with the solution t^2/4 dashed. From 0 the polygon stays at 0. From 10^(-k) it starts to rise after a few steps,
and the delay grows slowly with k. At t = 3 the polygons end at 2.425, 2.056, 1.900 and 1.792.

The method: the program checks the solutions by their derivatives on samples, and computes the polygons by the
Euler step and checks their end values.
"""

import math

from mhb.figlib import FULL, figure

COLS = ("series1", "series2", "series3", "series4")
KS = (2, 4, 8, 16)
H = 1 / 16


def sol(c1, c2, t):
    if t <= c1:
        return -(t - c1) ** 2 / 4
    if t >= c2:
        return (t - c2) ** 2 / 4
    return 0.0


def dsol(c1, c2, t):
    if t <= c1:
        return -(t - c1) / 2
    if t >= c2:
        return (t - c2) / 2
    return 0.0


for t in [-3 + 6 * i / 600 for i in range(601)]:
    assert abs(dsol(-1, 2, t) - math.sqrt(abs(sol(-1, 2, t)))) < 1e-12


def euler(y0):
    pts = [(0.0, y0)]
    for i in range(48):
        t, y = pts[-1]
        pts.append(((i + 1) * H, y + H * math.sqrt(abs(y))))
    return pts


POLYS = [euler(10.0 ** -k) for k in KS]
assert [round(p[-1][1], 3) for p in POLYS] == [2.425, 2.056, 1.9, 1.792]
assert all(y == 0 for _, y in euler(0.0))
TS = [3 * i / 300 for i in range(301)]
ALT = ("Two panels. Left: axes with t from -3 to 3. Grey half parabolas leave the t-axis upward to the right at t = "
       "0, 1 and 2, and downward to the left at t = 0, -1 and -2. One coloured solution comes up from below to the "
       "t-axis at -1, runs along it to 2, and rises after 2. Right: five broken lines on t from 0 to 3; one stays on "
       "the axis, three leave it after short delays and rise below a dashed parabola, and one, for k = 2, rises "
       "above it.")


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("n3-asc-peano-solutions", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def solutions(a, b):
    a.view(-3.5, 3.6, -2.5, 2.6)
    halo_axes(a, -3, 3.1, -2.3, 2.3, xlabel="t", ylabel="y", xticks=[-2, -1, 1, 2], yticks=[-2, 2], over=0.2)
    for c in (0, 1, 2):
        a.curve([(t, (t - c) ** 2 / 4) for t in TS if t >= c], color="muted", width=0.5)
        a.curve([(-t, -(t - c) ** 2 / 4) for t in TS if t >= c], color="muted", width=0.5)
    a.curve([(-3 + 6 * i / 600, sol(-1, 2, -3 + 6 * i / 600)) for i in range(601)], color="series1", width=1.1)
    a.caption = "solutions through $(0, 0)$"
    b.view(-0.3, 3.6, -0.3, 2.6)
    b.axes(0, 3.1, 0, 2.3, xlabel="t", ylabel="y", xticks=[1, 2, 3], yticks=[1, 2], over=0.2)
    b.curve([(t, t * t / 4) for t in TS], color="ink", width=0.6, dash="dashed")
    for p, col in zip(POLYS, COLS):
        b.polyline(p, color=col, width=0.7)
    b.polyline([(0, 0), (3, 0)], color="series5", width=1.0)
    b.label(POLYS[0][-1], "k = 2", pos="right", size="scriptsize", color=COLS[0])
    b.label(POLYS[3][-1], "k = 16", pos="right", size="scriptsize", color=COLS[3])
    b.caption = "Euler polygons, $h = 1/16$"
