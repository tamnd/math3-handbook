"""N1, Chapter 1, fig:reals-dedekind-cut. Two Dedekind cuts of the rationals.

Rationals p/q with q <= 12 in [0, 3]. (a) The cut of r = 3/2: the rationals below 3/2 in colour, the rest grey,
with 3/2 itself the least element of the rest. (b) The cut of sqrt 2: the rationals q > 0 with q^2 < 2 in colour,
the rest grey; an open circle marks the gap at sqrt 2. The method: the program sorts the rationals by the two rules
and checks that the rest of (b) has no element within 0.0001 of sqrt 2 from the left side.
"""

import math
from fractions import Fraction

from mhb.figlib import FULL, figure, style

QS = sorted({Fraction(p, q) for q in range(1, 13) for p in range(0, 3 * q + 1)})
R = Fraction(3, 2)
assert min(x for x in QS if x >= R) == R
assert all(x * x != 2 for x in QS)
R2 = math.sqrt(2)
S = 2.0

ALT = ("Two number lines from 0 to 3 with dots at many fractions. On the first, the dots below 3/2 are coloured "
       "and the rest are grey, and 3/2 is a larger grey dot, the first of the grey ones. On the second, the dots "
       "with square less than 2 are coloured and the rest are grey, and an open circle at the square root of 2 "
       "marks the place between them, which is no fraction.")


def line(c, below, mark, name):
    c.path([(-0.2, 0), (3 * S + 0.3, 0)], color="ink", width=style.AXIS, arrow="<->")
    for t in range(4):
        c.tick((t * S, 0), (0, 1), length=4.0)
        c.label((t * S, 0), str(t), pos="below", size="footnotesize", gap=3)
    for x in QS:
        c.point((float(x) * S, 0), r=1.0 if x.denominator > 2 else 1.5, color="accent" if below(x) else "muted")
    mark(c)
    c.caption = name


@figure("n1-dedekind-cut", size=(FULL, 1.85), panels=2, cols=1, alt=ALT)
def cuts(a, b):
    def mark_r(c):
        c.point((float(R) * S, 0), r=2.4, color="muted")
        c.label((float(R) * S, 0), r"r = \tfrac{3}{2}", pos="above", gap=4)

    def mark_s(c):
        c.point((R2 * S, 0), r=2.4, hollow=True, color="ink")
        c.label((R2 * S, 0), r"\sqrt{2}", pos="above", gap=4)

    line(a, lambda x: x < R, mark_r, r"the cut $r^*$")
    line(b, lambda x: x * x < 2, mark_s, r"the cut of $\sqrt{2}$")
