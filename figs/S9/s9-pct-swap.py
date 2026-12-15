"""S9, Chapter 6, fig:pct-swap. 8 % of 50 equals 50 % of 8: two percent bars, one for the whole 50 with 8 % marked
and one for the whole 8 with 50 % marked; both parts are 4."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s9 import percent_bar


@figure("s9-pct-swap", size=(FULL, 1.9), alt="Two bars. The first is 50 long with 8 percent shaded over 4. The second is 8 long with 50 percent shaded over 4.")
def swap(c):
    percent_bar(c, 50, 8, marks=(8,), length=10.0, at=(0, 1.6), size="small")
    percent_bar(c, 8, 50, marks=(50,), length=10.0, at=(0, 0), size="small")
    assert Fraction(8, 100) * 50 == Fraction(50, 100) * 8 == 4
