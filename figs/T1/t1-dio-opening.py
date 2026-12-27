"""T1, Chapter 9, fig:dio-opening. The primitive Pythagorean triples with hypotenuse at most 300.

The program lists the triples (m^2 - n^2, 2mn, m^2 + n^2) with m > n > 0 coprime and of opposite parity, checks
that there are 47 of them, and draws each as the two points (a, b) and (b, a). The quarter circles of radius 100,
200 and 300 are dashed: a triple with hypotenuse c lies on the circle of radius c.
"""

import math

from mhb.figlib import WIDE, figure

CMAX = 300
TRIPLES = sorted((m * m - n * n, 2 * m * n, m * m + n * n) for m in range(2, 18) for n in range(1, m)
                 if (m - n) % 2 == 1 and math.gcd(m, n) == 1 and m * m + n * n <= CMAX)
assert len(TRIPLES) == 47 and all(a * a + b * b == c * c for a, b, c in TRIPLES)
assert len({(a, b) for a, b, c in TRIPLES} | {(b, a) for a, b, c in TRIPLES}) == 94

ALT = ("The first quarter of the plane, both axes from 0 to 300. Ninety-four dots, the points (a, b) and (b, a) for "
       "the 47 primitive Pythagorean triples with hypotenuse at most 300. Dashed quarter circles of radius 100, 200 "
       "and 300. The dots are symmetric in the diagonal. Two labelled pairs lie almost on it: (20, 21) and (119, "
       "120) with their mirror images.")


@figure("t1-dio-opening", size=(WIDE, 3.6), aspect="equal", alt=ALT)
def plot(c):
    c.axes(0, 310, 0, 310, xlabel="a", ylabel="b", xticks=[100, 200, 300], yticks=[100, 200, 300], over=8,
           grid=False)
    for r in (100, 200, 300):
        c.arc((0, 0), r, 0, 90, color="muted", width=0.4, dash="dashed")
    for a, b, _ in TRIPLES:
        c.point((a, b), color="accent", r=1.1)
        c.point((b, a), color="accent", r=1.1)
    c.point((20, 21), color="accent", r=1.1, label="(20, 21)", pos="right", size="scriptsize")
    c.point((119, 120), color="accent", r=1.1, label="(119, 120)", pos="right", size="scriptsize")
