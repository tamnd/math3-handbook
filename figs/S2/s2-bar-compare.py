"""S2, Chapter 8, fig:bar-compare. Lan has 132 cards and Ben has 87. Two bars start at the same place; Lan's bar is longer, and the dashed end of Ben's row, under a brace, is the difference ?.

Method: compare_bars() of the school kit in proportion to 132 and 87, with the names on the left. The code checks the difference 45.
"""
from mhb.figlib import WIDE, figure
from mhb.figlib.school import compare_bars, kid

from s2kit import check

LAN, BEN = 132, 87
U = 0.05


ALT = ("Two bars that start at the same place on the left. Lan's bar, on top, is longer and shows 132. Ben's bar, "
       "below, shows 87, and after it a dashed box reaches to the end of Lan's bar, with a brace under it and a "
       "question mark.")


@figure("s2-bar-compare", size=(WIDE, 1.6), alt=ALT)
def compare(c):
    kid(c)
    check("difference", LAN - BEN, 45)
    compare_bars(c, LAN, BEN, str(LAN), str(BEN), names=("Lan", "Ben"), diff="?", unit=U, math=False)
