"""N9, Chapter 3, fig:plp-maximum. A chain of balls in a connected set, from x_0 to x.

U is the set of points with distance less than W from a wavy curve. The centers lie on the curve. The program checks
that each center lies in the ball before it, that x lies in the last ball, and that each closed ball lies in U.
"""

import math

from mhb.figlib import WIDE, figure

W, R = 1.05, 0.85
LEN = 6.6


def spine(x):
    return (x, 0.6 * math.sin(1.05 * x))


def normal(x):
    d = 0.63 * math.cos(1.05 * x)
    s = math.hypot(1, d)
    return (-d / s, 1 / s)


XS = [LEN * i / 300 for i in range(301)]
CENTERS = [0.0]
while spine(CENTERS[-1]) != spine(LEN) and math.dist(spine(CENTERS[-1]), spine(LEN)) > 0.77:
    x = CENTERS[-1]
    while math.dist(spine(x), spine(CENTERS[-1])) < 0.77:
        x += 0.001
    CENTERS.append(x)
P = [spine(x) for x in CENTERS]
END = spine(LEN)
assert all(math.dist(p, q) < R for p, q in zip(P, P[1:])) and math.dist(P[-1], END) < R


def edge(side):
    return [(spine(x)[0] + side * W * normal(x)[0], spine(x)[1] + side * W * normal(x)[1]) for x in XS]


def cap(x, turn):
    n = normal(x)
    a = math.atan2(n[1], n[0])
    return [(spine(x)[0] + W * math.cos(a + turn + math.pi * k / 40), spine(x)[1] + W * math.sin(a + turn + math.pi * k / 40))
            for k in range(41)]


# from the left end along the lower edge, around the right end, back along the upper edge, around the left end
BORDER = edge(-1) + cap(LEN, -math.pi) + edge(1)[::-1] + cap(0, 0)
assert all(math.dist(p, q) > R for p in P for q in BORDER)

ALT = (f"A long wavy region U with round ends. {len(P)} overlapping circles of one radius run through it from the point "
       "x_0 at the left to the point x at the right. The center of each circle is a dot inside the circle before it. "
       "The first circle is shaded.")


@figure("n9-plp-maximum", size=(WIDE * 0.95, 1.7), aspect="equal", alt=ALT)
def maximum(c):
    c.path(BORDER, closed=True, color="ink", width=0.8)
    c.region([(P[0][0] + R * math.cos(math.pi * k / 60), P[0][1] + R * math.sin(math.pi * k / 60)) for k in range(120)],
             color="series2", k=0.8)
    for i, p in enumerate(P):
        c.circle(p, R, color="series2" if i == 0 else "series1", width=0.9 if i == 0 else 0.6)
    for p in P[1:]:
        c.point(p, color="muted", r=1.3)
    c.point(P[0], label="x_0", pos="left", size="footnotesize", gap=5)
    c.point(END, label="x", pos="right", size="footnotesize", gap=5)
    q = edge(1)[180]
    c.label(q, "U", pos="above", size="footnotesize", gap=4)
