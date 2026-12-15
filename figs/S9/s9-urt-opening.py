"""S9, Chapter 3, fig:urt-opening. Two packs of yoghurt in a shop: (a) 6 pots for 54, (b) 8 pots for 64. Pack (a) costs
less, but a pot of pack (b) costs less: 54 / 6 = 9 and 64 / 8 = 8. The text asks which pack is the better buy."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from s9kit_urt import pack

PACKS = [(6, 54), (8, 64)]


@figure("s9-urt-opening", size=(FULL, 1.45), panels=2, share=True, alt="A pack of 6 pots of yoghurt with the price 54, and a pack of 8 pots with the price 64.")
def opening(a, b):
    for c, (n, price) in zip((a, b), PACKS):
        pack(c, n, cols=n // 2, price=str(price))
        c.caption = f"{n} pots for {price}"
    unit = [Fraction(p, n) for n, p in PACKS]
    assert unit == [9, 8] and PACKS[0][1] < PACKS[1][1]
