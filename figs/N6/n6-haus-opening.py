"""N6, Chapter 13, fig:haus-opening. Three sets, each covered by small sets, and the sum that fits each.

Left: the quarter circle of radius 1 is cut into 12 arcs of angle pi/24. Each arc lies in the disc whose diameter is
its chord, of length d = 2 sin(pi/48), so 12 discs cover the arc, and the sum of the diameters is 24 sin(pi/48),
about 1.5697, close to the length pi/2. Middle: the stages 0 to 3 of the Cantor middle-thirds set, one under the
other, and the 8 intervals of length 1/27 of the third stage, each in a box; with s = log 2/log 3 the sum of d^s is
8 * 27^(-s) = 1. Right: the unit square in 16 squares of side 1/4, each inside the disc through its corners, of
diameter sqrt(2)/4; the sum of d^2 is 16 * 2/16 = 2.

The program checks that every point of the arc (at 2000 sample points) lies in one of the 12 discs, that every point
of a 200 x 200 grid in the square lies in one of the 16 discs, and the three sums.
"""

import math

from mhb.figlib import FULL, figure

N_ARC = 12
D_ARC = 2 * math.sin(math.pi / (4 * N_ARC))
ARC_DISCS = []
for i in range(N_ARC):
    a0, a1 = i * math.pi / (2 * N_ARC), (i + 1) * math.pi / (2 * N_ARC)
    mid = ((math.cos(a0) + math.cos(a1)) / 2, (math.sin(a0) + math.sin(a1)) / 2)
    ARC_DISCS.append(mid)
for k in range(2001):
    t = k * math.pi / 4000
    p = (math.cos(t), math.sin(t))
    assert any(math.dist(p, c) <= D_ARC / 2 + 1e-12 for c in ARC_DISCS)
SUM_ARC = N_ARC * D_ARC
assert abs(SUM_ARC - 1.5697) < 1e-4 and SUM_ARC < math.pi / 2

S = math.log(2) / math.log(3)
STAGES = [[(0.0, 1.0)]]
for _ in range(3):
    STAGES.append([piece for a, b in STAGES[-1] for piece in ((a, a + (b - a) / 3), (b - (b - a) / 3, b))])
CANTOR = STAGES[3]
assert len(CANTOR) == 8 and abs(sum((b - a) ** S for a, b in CANTOR) - 1) < 1e-12

SQ = [((i + 0.5) / 4, (j + 0.5) / 4) for i in range(4) for j in range(4)]
D_SQ = math.sqrt(2) / 4
for i in range(200):
    for j in range(200):
        p = ((i + 0.5) / 200, (j + 0.5) / 200)
        assert any(math.dist(p, c) <= D_SQ / 2 + 1e-12 for c in SQ)
assert abs(len(SQ) * D_SQ ** 2 - 2) < 1e-12

ALT = ("Three panels. Left: a quarter circle covered by 12 small overlapping discs along it. Middle: four rows "
       "of intervals, the first four stages of the Cantor set, and the eight short intervals of the last row "
       "each inside a small box. Right: a unit square cut into a 4 by 4 grid, with a disc around each small "
       "square.")


@figure("n6-haus-opening", size=(FULL, 1.75), panels=3, share=False, alt=ALT)
def opening(a, b, c):
    for p in ARC_DISCS:
        a.circle(p, D_ARC / 2, color="series1", width=0.5)
    a.path([(math.cos(t * math.pi / 400), math.sin(t * math.pi / 400)) for t in range(201)], color="ink", width=1.0)
    a.view(-0.1, 1.15, -0.1, 1.15)
    a.caption = r"$\sum d_j \approx 1.570$"
    for level, pieces in enumerate(STAGES):
        y = 0.9 - 0.3 * level
        for x0, x1 in pieces:
            b.segment((x0, y), (x1, y), color="ink" if level == 3 else "muted", width=2.0 if level == 3 else 1.2)
    for x0, x1 in CANTOR:
        b.polygon([(x0, -0.07), (x1, -0.07), (x1, 0.07), (x0, 0.07)], color="series1", width=0.6)
    b.view(-0.05, 1.05, -0.2, 1.0)
    b.caption = r"$\sum d_j^{\,s} = 1$"
    c.region([(0, 0), (1, 0), (1, 1), (0, 1)], color="series2")
    for k in range(5):
        c.segment((k / 4, 0), (k / 4, 1), color="muted", width=0.4)
        c.segment((0, k / 4), (1, k / 4), color="muted", width=0.4)
    for p in SQ:
        c.circle(p, D_SQ / 2, color="series1", width=0.5)
    c.view(-0.12, 1.12, -0.12, 1.12)
    c.caption = r"$\sum d_j^{\,2} = 2$"
