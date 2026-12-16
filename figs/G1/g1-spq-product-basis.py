"""G1, Chapter 3, fig:spq-product-basis. Basic open sets of products.

(a) In R^2 = R x R the basic open sets are the open rectangles U x V. Around the point p = (0.6, 0.5) the disc of
radius 0.4 holds the rectangle (0.35, 0.85) x (0.25, 0.75), and that rectangle holds the disc of radius 0.25. The
program checks both inclusions at the corners, so the product topology of R x R is the metric topology of the plane.
(b) A point of R^omega drawn coordinate by coordinate: one vertical copy of R for each n = 1, ..., 10. A basic open
set restricts finitely many coordinates (here n = 1, 2, 4) to open intervals and leaves the others free.
"""

import math

from mhb.figlib import FULL, figure

P = (0.6, 0.5)
RECT = (0.35, 0.85, 0.25, 0.75)
corners = [(x, y) for x in RECT[:2] for y in RECT[2:]]
assert all(math.dist(P, q) < 0.4 for q in corners)                       # the rectangle is inside the big disc
assert min(P[0] - RECT[0], RECT[1] - P[0], P[1] - RECT[2], RECT[3] - P[1]) >= 0.25   # the small disc is inside
Y = [0.15, -0.2, 0.05, 0.25, -0.1, 0.18, 0.0, -0.15, 0.1, 0.22]        # the coordinates of a point x
RESTRICT = {1: 0.16, 2: 0.12, 4: 0.14}                                     # n: half the length of the interval
ALT = ("Two panels. (a) A point p in the plane with a dashed circle round it, an open rectangle inside the circle, "
       "and a smaller dashed circle inside the rectangle. (b) Ten vertical lines numbered 1 to 10 with a dot on each, "
       "the coordinates of a point x. On lines 1, 2 and 4 a short thick interval round the dot is marked; the other "
       "lines are drawn thick along their whole length, since those coordinates are free.")


@figure("g1-spq-product-basis", size=(FULL, 2.0), panels=2, alt=ALT)
def product_basis(a, b):
    a.view(-0.05, 1.3, -0.05, 1.05)
    a.circle(P, 0.4, color="muted", width=0.7, dash="dashed")
    x0, x1, y0, y1 = RECT
    a.region([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="accent", k=0.75, edge="accent")
    a.circle(P, 0.25, color="ink", width=0.6, dash="dashed")
    a.point(P, label="p", pos="above right")
    a.label((x1, y0), r"U \times V", pos="below right", size="footnotesize", color="accent", gap=2)
    b.view(0.1, 2.55, -0.62, 0.55)
    for n in range(1, 11):
        x = 0.22 * n
        free = n not in RESTRICT
        b.segment((x, -0.48), (x, 0.48), color="accent" if free else "muted", width=2.2 if free else 0.6)
        if not free:
            h = RESTRICT[n]
            b.segment((x, Y[n - 1] - h), (x, Y[n - 1] + h), color="accent", width=2.6)
        b.point((x, Y[n - 1]), r=1.5)
        b.label((x, -0.48), str(n), pos="below", size="footnotesize", gap=3)
    b.label((2.25, Y[9]), "x", pos="right", size="footnotesize", gap=2)
