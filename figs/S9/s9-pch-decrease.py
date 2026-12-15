"""S9, Chapter 7, fig:pch-decrease. A coat costs 80 and the shop takes 20 % off. The dashed part, 20 % of 80 = 16, is
cut away, and the new price is the grey part, 80 % of 80 = 64."""

from mhb.figlib import FULL, figure
from s9kit_pch import change_bar


@figure("s9-pch-decrease", size=(FULL, 1.0), alt="A bar of 100 percent over 80 with the last 20 percent dashed and cut away; the grey part is 80 percent over 64.")
def decrease(c):
    assert 80 * 20 % 100 == 0 and 80 - 80 * 20 // 100 == 64
    change_bar(c, 0, 100, 80, 0.09, value_base="80", value_new="64")
    c.brace((100 * 0.09, -0.55), (80 * 0.09, -0.55), r"-16", size="small")
