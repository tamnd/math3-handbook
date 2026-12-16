"""A4, Chapter 3, fig:idom-localization. The fractions of Z_(3) with small denominators, on the line from 0 to 2.

Row b holds the fractions a/b in lowest terms with denominator b, for b = 1, ..., 9. A fraction is in Z_(3) exactly
when 3 does not divide its denominator: those rows have filled dots, and the rows b = 3, 6, 9 have hollow dots. The
program lists the fractions with Python's Fraction and checks that Z_(3) is closed under sums and products of the
fractions drawn.
"""

from fractions import Fraction
from math import gcd

from mhb.figlib import FULL, figure, style

B = 9
ROWS = {b: [Fraction(a, b) for a in range(0, 2 * b + 1) if gcd(a, b) == 1 or (b == 1)] for b in range(1, B + 1)}
for b, fr in ROWS.items():
    assert all(f.denominator == b for f in fr)
IN = [f for fr in ROWS.values() for f in fr if f.denominator % 3]
assert all((x + y).denominator % 3 and (x * y).denominator % 3 for x in IN for y in IN)
assert len(ROWS[3]) == 4 and len(ROWS[1]) == 3

ALT = ("Nine rows of dots above a number line from 0 to 2. Row b, counted from the bottom, holds the fractions a/b "
       "in lowest terms between 0 and 2. The dots are filled in the rows 1, 2, 4, 5, 7 and 8, and hollow in the "
       "rows 3, 6 and 9, whose fractions have a denominator divisible by 3 and are not in Z_(3).")


@figure("a4-idom-localization", size=(FULL, 2.6), alt=ALT)
def localization(c):
    X, Y = 2.3, 0.22
    c.path([(-0.05, 0), (2 * X + 0.2, 0)], color="muted", width=style.AXIS, arrow="->")
    for t in range(0, 3):
        c.path([(t * X, -0.05), (t * X, 0.05)], color="muted", width=style.AXIS)
        c.label((t * X, -0.05), str(t), pos="below", size="scriptsize")
    for b, fr in ROWS.items():
        y = b * Y
        hollow = b % 3 == 0
        c.path([(0, y), (2 * X, y)], color="light", width=style.GRID)
        for f in fr:
            c.point((float(f) * X, y), color="muted" if hollow else "accent", r=1.6, hollow=hollow)
        c.label((-0.08, y), f"b = {b}", pos="left", size="tiny", math=False)
