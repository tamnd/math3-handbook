"""N3, Chapter 9, fig:baire-nested-balls.

The proof of the Baire category theorem in the plane. Each curve C_n is a closed set with empty interior, so its
complement U_n is a dense open set. The closed ball B_n lies inside B_(n - 1) and misses C_n, so it lies in U_n.
Each radius is 0.38 times the one before. Panel (a) shows B_1 and B_2 with C_1 and C_2; panel (b) enlarges the
square around B_2 and shows B_3 and B_4 with C_3 and C_4.

The method: the curve C_n (n >= 2) is a wavy line through the centre of B_(n - 1), and the centre of B_n lies at
0.55 r_(n - 1) from it on one side. The program checks on samples that the distance from the centre of B_n to C_n
is more than r_n, and that |c_n - c_(n - 1)| + r_n < r_(n - 1), so that the closed balls are nested.
"""

import math

from mhb.figlib import FULL, figure, style

R1, C1 = 0.3, (0.52, 0.46)
ANGLES = (0.35, 2.1, 0.95, 2.6)
SIDES = (1, -1, 1, -1)


def unit(th):
    return (math.cos(th), math.sin(th)), (-math.sin(th), math.cos(th))


def wavy(q, th, scale):
    d, m = unit(th)
    ts = [-3 + 6 * i / 3000 for i in range(3001)]
    return [(q[0] + scale * (t * d[0] + 0.12 * math.sin(4 * t) * m[0]),
             q[1] + scale * (t * d[1] + 0.12 * math.sin(4 * t) * m[1])) for t in ts]


def dist(p, pts):
    return min(math.hypot(p[0] - a, p[1] - b) for a, b in pts)


BALLS, CURVES = [(C1, R1)], []
d, m = unit(ANGLES[0])
CURVES.append(wavy((C1[0] - 1.2 * R1 * m[0], C1[1] - 1.2 * R1 * m[1]), ANGLES[0], 0.5))
for n in range(1, 4):
    (cx, cy), r = BALLS[-1]
    d, m = unit(ANGLES[n])
    CURVES.append(wavy((cx, cy), ANGLES[n], 2.5 * r))
    s = SIDES[n]
    BALLS.append(((cx + s * 0.55 * r * m[0], cy + s * 0.55 * r * m[1]), 0.38 * r))
for n, ((c, r), cur) in enumerate(zip(BALLS, CURVES)):
    assert dist(c, cur) > r * 1.05, n
for (c, r), (c2, r2) in zip(BALLS, BALLS[1:]):
    assert math.hypot(c[0] - c2[0], c[1] - c2[1]) + r2 < r
COLS = ("series1", "series2", "series3", "series4")
ALT = ("Two square panels. In the first, two wavy curves cross the square, and a large disc avoids the first curve, "
       "but the second curve cuts through it. A smaller disc lies inside the large one, on one side of the second "
       "curve. The second panel enlarges the square around the smaller disc: two more wavy curves cross it, and two "
       "more discs, each inside the one before, avoid them in turn.")


def disc(c, n, ball):
    (x, y), r = ball
    pts = [(x + r * math.cos(2 * math.pi * i / 120), y + r * math.sin(2 * math.pi * i / 120)) for i in range(120)]
    c.region(pts, color=COLS[n], k=0.85)
    c.circle((x, y), r, color=COLS[n], width=0.7)


@figure("n3-baire-nested-balls", size=(FULL * 0.8, 2.5), panels=2, share=False, aspect="equal", alt=ALT)
def nested(a, b):
    a.view(0, 1, 0, 1)
    a.polyline([(0, 0), (1, 0), (1, 1), (0, 1), (0, 0)], color="muted", width=0.4)
    for n in (0, 1):
        disc(a, n, BALLS[n])
        a.curve(CURVES[n], color=COLS[n], width=0.9)
    (x, y), r = BALLS[1]
    a.polyline([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r), (x - r, y - r)], color="ink",
               width=0.5, dash="dashed")
    a.label((BALLS[0][0][0], BALLS[0][0][1] + BALLS[0][1]), "B_1", pos="below", size="footnotesize",
            color=COLS[0])
    a.label((x, y), "B_2", size="footnotesize", color=COLS[1])
    a.caption = "$B_1$ and $B_2$"
    b.view(x - r, x + r, y - r, y + r)
    b.polyline([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r), (x - r, y - r)], color="ink",
               width=0.5, dash="dashed")
    disc(b, 1, BALLS[1])
    for n in (2, 3):
        disc(b, n, BALLS[n])
        b.curve(CURVES[n], color=COLS[n], width=0.9)
    b.curve(CURVES[1], color=COLS[1], width=0.9)
    (x3, y3), r3 = BALLS[2]
    b.label((x3, y3 - r3), "B_3", pos="above", size="footnotesize", color=COLS[2])
    b.label(BALLS[3][0], "B_4", pos="center", size="scriptsize", color=COLS[3])
    b.caption = "$B_2$, $B_3$ and $B_4$"
