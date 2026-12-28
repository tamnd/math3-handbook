"""G14, Chapter 12, fig:chgr-excision. A conic C, the plane with a line L, and the complement U of C."""

import math

from mhb.figlib import FULL, figure

# the conic x^2/A^2 + y^2/B^2 = 1 and the line y = x/3 + 1/5
A, B, M, Q = 1.3, 0.85, 1 / 3, 0.2
aa, bb, cc = 1 / A ** 2 + M ** 2 / B ** 2, 2 * M * Q / B ** 2, Q ** 2 / B ** 2 - 1
root = math.sqrt(bb * bb - 4 * aa * cc)
MEET = [((-bb + s * root) / (2 * aa)) for s in (-1, 1)]
MEET = [(x, M * x + Q) for x in MEET]
assert len(MEET) == 2 and all(abs((x / A) ** 2 + (y / B) ** 2 - 1) < 1e-12 for x, y in MEET)

ALT = ("Three pictures with arrows between them. Left: a conic C, with the group Z [C]. Middle: the plane with C and a line "
       "L that meets C in two points, with the group Z [L]. Right: the plane without C, with a dashed conic, and the line "
       "without two points, with the group Z/2. The first arrow sends [C] to 2[L], and the second one is onto.")
W, H, STEP = 1.9, 1.25, 5.1


@figure("g14-chgr-excision", size=(FULL, 1.9), alt=ALT)
def excision(c):
    ring = [(A * math.cos(math.radians(3 * i)), B * math.sin(math.radians(3 * i))) for i in range(121)]
    ends = [(x, M * x + Q) for x in (-1.75, 1.75)]
    for k in range(3):
        dx = k * STEP
        if k:
            c.region([(dx + x, y) for x, y in ((-W, -H), (W, -H), (W, H), (-W, H))], color="muted", k=0.94, edge="muted",
                     width=0.5)
            c.segment((dx + ends[0][0], ends[0][1]), (dx + ends[1][0], ends[1][1]), color="series2", width=1.3)
            c.label((dx + ends[1][0] - 0.1, ends[1][1]), "L", pos="above", color="series2", size="small", gap=4)
        c.curve([(dx + x, y) for x, y in ring], color="muted" if k == 2 else "series1", width=1.3,
                dash="dashed" if k == 2 else "solid")
        if k < 2:
            c.label((dx, -B), "C", pos="above", color="series1", size="small", gap=5)
        for x, y in MEET if k else ():
            c.point((dx + x, y), color="ink", r=2.4, hollow=k == 2)
    c.label((0, -H), r"A_1(C) = \mathbb{Z}\,[C]", pos="below", size="small", gap=6)
    c.label((STEP, -H), r"A_1(\mathbb{P}^2) = \mathbb{Z}\,[L]", pos="below", size="small", gap=6)
    c.label((2 * STEP, -H), r"A_1(U) = \mathbb{Z}/2", pos="below", size="small", gap=6)
    c.arrow((1.6, 0), (STEP - W - 0.25, 0), width=0.8)
    c.arrow((STEP + W + 0.3, 0), (2 * STEP - W - 0.3, 0), width=0.8)
    c.label(((1.6 + STEP - W - 0.25) / 2, 0), r"[C] \mapsto 2[L]", pos="above", size="footnotesize", gap=8)
