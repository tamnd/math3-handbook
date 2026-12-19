"""N3, Chapter 2, fig:mtop-dense-rationals.

Left: the rational numbers p/q in [0, 1] in lowest terms with q <= 8, as ticks whose length falls as q grows. Right:
the points (i/6, j/6) of the unit square and a disc of radius 0.2 that contains several of them.

The method: the program lists the fractions with Fraction and checks that there are 1 + sum of phi(q) for q <= 8,
that is 23, and counts the grid points in the disc.
"""

import math
from fractions import Fraction

from mhb.figlib import FULL, figure

FR = sorted({Fraction(p, q) for q in range(1, 9) for p in range(0, q + 1)})
phi = lambda n: sum(1 for k in range(1, n + 1) if math.gcd(k, n) == 1)  # noqa: E731
assert len(FR) == 1 + sum(phi(q) for q in range(1, 9)) == 23
GRID = [(i / 6, j / 6) for i in range(7) for j in range(7)]
CEN, RAD = (0.58, 0.43), 0.2
inside = [p for p in GRID if math.dist(p, CEN) < RAD]
assert len(inside) >= 3
ALT = ("Two panels. Left: the interval from 0 to 1 with ticks at the fractions with denominators up to 8; the tick "
       "at 1/2 is long and the ticks at eighths are short. Right: the unit square with a 7 by 7 grid of dots at "
       "the multiples of 1/6, and a small shaded disc that contains several dots.")


@figure("n3-mtop-dense-rationals", size=(FULL, 1.9), panels=2, share=False, ratios=(1.6, 1), alt=ALT)
def dense(a, b):
    a.view(-0.08, 1.08, -0.35, 0.5)
    a.segment((0, 0), (1, 0), color="ink", width=0.6)
    for f in FR:
        a.tick((float(f), 0), (0, 1), length=18.0 / f.denominator ** 0.8, color="accent")
    for f in (Fraction(0), Fraction(1, 2), Fraction(1)):
        # The ticks at 0 and 1 are the longest, so their labels sit lower.
        a.label((float(f), 0), str(f), pos="below", size="footnotesize", gap=11 if f.denominator == 1 else 4)
    a.caption = r"$p/q$ in $[0, 1]$, $q \le 8$"

    b.view(-0.1, 1.1, -0.1, 1.1)
    b.path([(0, 0), (1, 0), (1, 1), (0, 1)], color="muted", width=0.5, closed=True)
    b.region([(CEN[0] + RAD * math.cos(t), CEN[1] + RAD * math.sin(t)) for t in [k * math.pi / 36 for k in range(72)]])
    b.circle(CEN, RAD, color="accent", width=0.7)
    for p in GRID:
        b.point(p, color="accent" if p in inside else "ink", r=1.0)
    b.caption = r"$(i/6, j/6)$ in the square"
