"""S9, Chapter 3, fig:urt-unit-bars. 3 kg of apples cost 12. (a) Bars of 3 equal boxes, one box for each kilogram:
each box of the price is 12 / 3 = 4, the price of 1 kg. (b) 5 kg are 5 boxes of 4, which is 20."""

from mhb.figlib import FULL, figure
from _s9 import ratio_bars

KG, PRICE = 3, 12


@figure("s9-urt-unit-bars", size=(FULL, 1.3), panels=2, ratios=(3, 5), share=True, alt="Left: bars of 3 boxes for 3 kg and 3 boxes for the price 12, each price box 4. Right: 5 boxes of 1 kg and 5 boxes of 4, which make 20.")
def unit_bars(a, b):
    assert PRICE % KG == 0
    u = PRICE // KG
    ratio_bars(a, [("kg", KG), ("price", KG)], unit=0.8, fills=["white", "white"], totals=[str(KG), str(PRICE)])
    for k in range(KG):
        a.label((0.4 + 0.8 * k, 0.31), "1", pos="center")
        a.label((0.4 + 0.8 * k, -0.63), str(u), pos="center", color="accent")
    a.caption = r"$12 \div 3 = 4$ for 1 kg"
    n = 5
    ratio_bars(b, [("kg", n), ("price", n)], unit=0.8, fills=["white", "white"], totals=[str(n), str(n * u)])
    for k in range(n):
        b.label((0.4 + 0.8 * k, 0.31), "1", pos="center")
        b.label((0.4 + 0.8 * k, -0.63), str(u), pos="center", color="accent")
    b.caption = r"$5 \times 4 = 20$ for 5 kg"
