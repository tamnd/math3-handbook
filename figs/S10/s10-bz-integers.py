"""S10, Chapter 1, fig:bz-integers. The integers from -8 to 8 as dots at the whole steps of the number line, and
three numbers that are not integers, -2.5, 1/2 and 3.75, as rings between the dots."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s10 import nf, signed_line

U = 0.3
NOT = [Fraction(-5, 2), Fraction(1, 2), Fraction(15, 4)]


@figure("s10-bz-integers", size=(FULL, 1.2), alt="A number line from -8 to 8 with a dot at every whole step. Rings above the line at -2.5, one half and 3.75 mark numbers between the dots.")
def integers(c):
    X = signed_line(c, -8, 8, unit=U)
    for k in range(-8, 9):
        c.point((X(k), 0), color="accent", r=2.0)
    for v in NOT:
        assert v.denominator != 1
        c.point((X(v), 0), color="ink", r=2.0, hollow=True)
        c.label((X(v), 0.05), nf(v, "always") if v.denominator == 2 and abs(v) < 1 else nf(v), pos="above", size="footnotesize", gap=3)
