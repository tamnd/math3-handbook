"""S9, Chapter 3, fig:urt-two-unit-rates. The two unit rates of 3 kg for 12, in one ratio table: divide both rows by 3
to get 4 for 1 kg, or divide both rows by 12 to get 0.25 kg for 1. The helper asserts that the columns are in one
ratio."""

from mhb.figlib import FULL, figure
from _s9 import ratio_table

COLS = [(3, 12), (1, 4), ("1/4", 1)]


@figure("s9-urt-two-unit-rates", size=(FULL, 1.6), alt="A ratio table with the columns 3 kg for 12, 1 kg for 4, and 0.25 kg for 1. Arrows divide by 3 above the table and by 12 under it.")
def two_rates(c):
    from fractions import Fraction
    cols = [(Fraction(a), Fraction(b)) for a, b in COLS]
    ratio_table(c, ["mass (kg)", "price"], cols, cell=(1.4, 0.7), name_w=2.4, marked=(1, 2),
                ops_top=[(0, 1, r"\div 3")], ops_bottom=[(0, 2, r"\div 12")])
    assert cols[0][1] / cols[0][0] == 4 and cols[0][0] / cols[0][1] == Fraction(1, 4)
