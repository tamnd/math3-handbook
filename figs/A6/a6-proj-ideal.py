"""A6, Chapter 3, fig:proj-ideal. The ideal I = (2, 1 + sqrt(-5)) of Z[sqrt(-5)] as a lattice in the complex plane.

Left: the ring Z[sqrt(-5)], the points a + b sqrt(-5), with its basis cell 0, 1, 1 + sqrt(-5), sqrt(-5). Right: the
points of I, which are the a + b sqrt(-5) with a = b mod 2, and the cell 0, 2, 3 + sqrt(-5), 1 + sqrt(-5) spanned
by its Z-basis 2, 1 + sqrt(-5). The program checks that the Z-span of the four products 2, 2 sqrt(-5), 1 + sqrt(-5)
and (1 + sqrt(-5)) sqrt(-5) = -5 + sqrt(-5) is the set a = b mod 2 (so I is that lattice and has index 2), that
the cell of I has twice the area of the cell of the ring, and that I is not principal: a generator would have a
norm a^2 + 5 b^2 dividing N(2) = 4 and N(1 + sqrt(-5)) = 6, so a norm 1 or 2; norm 1 gives the whole ring, which
has index 1, and no element has norm 2.
"""

import itertools
import math

from mhb.figlib import FULL, figure

S5 = math.sqrt(5)
R = 4
# Z-combinations of the four generators of I as a Z-module, as pairs (a, b) for a + b sqrt(-5).
GENS = [(2, 0), (0, 2), (1, 1), (-5, 1)]
SPAN = set()
for cs in itertools.product(range(-6, 7), repeat=4):
    a = sum(c * g[0] for c, g in zip(cs, GENS))
    b = sum(c * g[1] for c, g in zip(cs, GENS))
    if abs(a) <= R and abs(b) <= 2:
        SPAN.add((a, b))
BOX = {(a, b) for a in range(-R, R + 1) for b in range(-2, 3)}
assert SPAN == {(a, b) for (a, b) in BOX if (a - b) % 2 == 0}
assert (2 * 1 - 0 * 1) == 2 * (1 * 1 - 0 * 0)            # det of the cell (2, 0), (1, 1) is twice det (1, 0), (0, 1)


def norm(a, b):
    return a * a + 5 * b * b


assert norm(2, 0) == 4 and norm(1, 1) == 6 and math.gcd(4, 6) == 2
assert not any(norm(a, b) == 2 for a in range(-3, 4) for b in range(-3, 4))

ALT = ("Two panels drawn at one scale, the real axis across and the imaginary axis up. Left: the points a plus b "
       "root minus 5 of the ring, in rows at heights 0, plus and minus root 5, one point at each integer, with the "
       "cell 0, 1, 1 plus root minus 5, root minus 5 tinted. Right: the same grid in grey with the points of I in "
       "the accent colour: on the real axis the even integers, on the rows above and below the odd ones, so the "
       "points of I form a checkerboard. The cell 0, 2, 3 plus root minus 5, 1 plus root minus 5 is tinted; it has "
       "twice the area of the cell on the left.")

XS, YS = range(-3, 4), (-1, 0, 1)


def frame(c):
    c.segment((-3.5, 0), (3.5, 0), color="light", width=0.4)
    c.segment((0, -1.35 * S5), (0, 1.35 * S5), color="light", width=0.4)


@figure("a6-proj-ideal", size=(FULL, 2.3), panels=2, alt=ALT)
def ideal(left, right):
    frame(left)
    left.region([(0, 0), (1, 0), (1, S5), (0, S5)], color="accent")
    for a in XS:
        for b in YS:
            left.point((a, b * S5), r=1.8)
    left.label((1, 0), "1", pos="below right", size="footnotesize")
    left.label((0, S5), r"\sqrt{-5}", pos="above left", size="footnotesize")
    left.label((-3.4, 1.25 * S5), r"\mathbb{Z}[\sqrt{-5}]", pos="right")
    frame(right)
    right.region([(0, 0), (2, 0), (3, S5), (1, S5)], color="accent")
    for a in XS:
        for b in YS:
            inside = (a - b) % 2 == 0
            right.point((a, b * S5), color="accent" if inside else "light", r=2.3 if inside else 1.6)
    right.label((2, 0), "2", pos="below right", size="footnotesize", color="accent")
    right.label((1, S5), r"1 + \sqrt{-5}", pos="above", size="footnotesize", color="accent")
    right.label((-3.4, 1.25 * S5), r"I = (2, 1 + \sqrt{-5})", pos="right", color="accent")
