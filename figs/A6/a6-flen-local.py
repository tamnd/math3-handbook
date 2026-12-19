"""A6, Chapter 9, fig:flen-local. The fractions a/b of Z_(2) with |a| <= 6 and b in {1, 3, 5, 7}.

The point (a, b) stands for a/b. The columns with a even, the non-units, are in the accent colour, and the columns
with a odd, the units, in the ink colour. The program checks that the sum of two fractions with even numerators
and odd denominators has an even numerator and an odd denominator.
"""

from fractions import Fraction
from itertools import product

from mhb.figlib import FULL, figure

AS = range(-6, 7)
BS = [1, 3, 5, 7]
NONUNITS = [Fraction(a, b) for a, b in product(AS, BS) if a % 2 == 0]
for x, y in product(NONUNITS, NONUNITS):
    s = x + y
    assert s.denominator % 2 == 1 and s.numerator % 2 == 0

ALT = ("A grid of dots at the points a, b with a from minus 6 to 6 and b equal to 1, 3, 5 and 7. Each dot stands for "
       "the fraction a over b. The columns with a even are in the accent colour: they are the non-units, the ideal "
       "2 Z localized at 2. The columns with a odd are the units.")

SX, SY = 0.36, 0.32


@figure("a6-flen-local", size=(FULL, 1.8), alt=ALT)
def local(c):
    c.path([(SX * -6.6, 0), (SX * 6.8, 0)], color="muted", width=0.5)
    c.path([(0, 0), (0, SY * 7.6)], color="muted", width=0.5)
    for a in AS:
        c.label((SX * a, -0.05), str(a), pos="below", size="footnotesize", color="muted")
        for b in BS:
            c.point((SX * a, SY * b), r=1.6, color="accent" if a % 2 == 0 else "ink")
    for b in BS:
        c.label((SX * -6.6, SY * b), str(b), pos="left", size="footnotesize", color="muted")
    c.label((SX * 7.0, 0), "a", pos="right", size="footnotesize", color="muted")
    c.label((SX * -6.6, SY * 8.2), "b", pos="left", size="footnotesize", color="muted")
