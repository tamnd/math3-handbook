"""S9, Chapter 5, fig:dnl-km-m. Kilometres and metres on a double number line: 1 km for every 1000 m. (a) The
conversion factor 1000 at the tick of 1 km; (b) 2.4 km is 2400 m, and 650 m is 0.65 km."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s9 import double_line

F = Fraction


@figure("s9-dnl-km-m", size=(FULL, 1.3), alt="A double number line with kilometres 0, 0.65, 1, 2 and 2.4 on top and metres 0, 650, 1000, 2000 and 2400 below.")
def km_m(c):
    km = [0, F(65, 100), 1, 2, F(24, 10)]
    m = [0, 650, 1000, 2000, 2400]
    double_line(c, km, m, length=9.0, top_end=F(25, 10), names=("km", "m"), marked=(2,))
    assert all(x * 1000 == y for x, y in zip(km, m))
