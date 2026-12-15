"""S9, Chapter 7, fig:pch-opening. A bike cost 80 and its price goes up by 25 %. The old price is 100 % and the new
price is 125 % of the old price: 80 + 20 = 100. The grey part is the old price and the tinted part is the increase."""

from mhb.figlib import FULL, figure
from s9kit_pch import change_bar

OLD, P = 80, 25


@figure("s9-pch-opening", size=(FULL, 1.8), alt="Two bars. The old price is a grey bar of 100 percent over 80. The new price is the same grey bar with a tinted part of 25 percent added, 125 percent over 100.")
def opening(c):
    u = 0.07
    inc = OLD * P // 100
    assert OLD * P % 100 == 0 and inc == 20
    change_bar(c, 1.9, 100, 100, u, value_new=str(OLD), name="old")
    change_bar(c, 0, 100, 100 + P, u, value_base=str(OLD), value_new=str(OLD + inc), name="new")
    c.brace(((100 + P) * u, -0.55), (100 * u, -0.55), r"+20", size="small")
