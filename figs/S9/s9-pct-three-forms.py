"""S9, Chapter 6, fig:pct-three-forms. One part, three names: 3/4 of a bar, 75 % and 0.75. A bar cut in 4 equal parts
with 3 shaded, over a percent bar with 0 %, 25 %, 50 %, 75 % and 100 % and the decimals 0, 0.25, 0.5, 0.75 and 1."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s9 import percent_bar


@figure("s9-pct-three-forms", size=(FULL, 1.0), alt="A bar shaded up to 75 percent with ticks at 25, 50 and 75 percent over the decimals 0.25, 0.5 and 0.75 and the whole 1.")
def three_forms(c):
    percent_bar(c, 1, 75, marks=(25, 50, 75), length=10.0)
    assert Fraction(3, 4) == Fraction(75, 100)
