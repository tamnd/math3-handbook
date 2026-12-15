"""S9, Chapter 7, fig:pch-find. Finding a percent change: a plant grows from 40 cm to 52 cm. The change is 12 cm, and
12 is 30 % of the old height 40, so the plant grew by 30 %. The old height is the whole."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from s9kit_pch import change_bar


@figure("s9-pch-find", size=(FULL, 1.0), alt="A bar of 100 percent over 40 cm with a tinted part added up to 52 cm; the percent at the end is unknown and the tinted part is braced as 12 cm.")
def find(c):
    u = 0.07
    assert Fraction(12, 40) * 100 == 30
    change_bar(c, 0, 100, 130, u, value_base=r"40\text{ cm}", value_new=r"52\text{ cm}", pct_new="?")
    c.brace((100 * u, 0.6 + 0.65), (130 * u, 0.6 + 0.65), r"+12\text{ cm}", size="small")
