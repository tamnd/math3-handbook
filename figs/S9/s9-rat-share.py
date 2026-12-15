"""S9, Chapter 1, fig:rat-share. Mai and Leo share 35 stickers in the ratio 3 : 4. The bars have 7 equal boxes in all,
so each box is 35 / 7 = 5, and the shares are 15 and 20."""

from mhb.figlib import FULL, figure
from _s9 import ratio_bars

MAI, LEO, TOTAL = 3, 4, 35


@figure("s9-rat-share", size=(FULL, 1.35), alt="Bars of 3 boxes for Mai and 4 boxes for Leo, each box 5, with totals 15 and 20 and a brace of 35 for both bars.")
def share(c):
    n = MAI + LEO
    assert TOTAL % n == 0
    box = TOTAL // n
    ratio_bars(c, [("Mai", MAI), ("Leo", LEO)], unit=0.9, unit_label=str(box),
               totals=[str(MAI * box), str(LEO * box)], whole=str(TOTAL))
    assert MAI * box + LEO * box == TOTAL
