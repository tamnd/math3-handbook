"""S2, Chapter 8, fig:bar-fewer. "Kim has 25 fewer cards than Ben. Kim has 60. How many does Ben have?": Ben's bar ? is the longer one on top, Kim's bar 60 is under it, and the dashed end under a brace is the difference 25.

Method: compare_bars() of the school kit in proportion to 85 and 60, with the names on the left. The code checks that 60 + 25 = 85.
"""
from mhb.figlib import WIDE, figure
from mhb.figlib.school import compare_bars, kid

from s2kit import check

KIM, FEWER = 60, 25
BEN = KIM + FEWER
U = 0.07


ALT = ("Two bars that start at the same place on the left. Ben's bar, on top, is longer and has a question mark in "
       "it. Kim's bar, below, shows 60, and after it a dashed box with a brace under it shows 25.")


@figure("s2-bar-fewer", size=(WIDE, 1.6), alt=ALT)
def fewer(c):
    kid(c)
    check("Ben", BEN, 85)
    compare_bars(c, BEN, KIM, "?", str(KIM), names=("Ben", "Kim"), diff=str(FEWER), unit=U, math=False)
