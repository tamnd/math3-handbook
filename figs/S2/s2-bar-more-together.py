"""S2, Chapter 8, fig:bar-more-together. "Lan has 36 shells. Ben has 18 more than Lan. How many shells do they have together?": Lan's bar 36; under it Ben's bar, made of a part as long as Lan's bar (36) and a part 18; a brace on the right of both bars with ?.

Method: bar() of the school kit for each row, in proportion; Ben's first part has the same length and fill as Lan's bar; brace() from the top of Lan's bar to the bottom of Ben's bar, on the right. The code checks Ben's 54 and the total 90.
"""
from mhb.figlib import WIDE, figure
from mhb.figlib.school import bar, kid
from mhb.figlib import tint

from s2kit import check

LAN, MORE = 36, 18
BEN = LAN + MORE
U = 0.12
H = 0.6


ALT = ("Lan's bar shows 36. Under it, Ben's bar has a part just as long, also 36, and then a part 18. A brace on "
       "the right goes round both bars and has a question mark.")


@figure("s2-bar-more-together", size=(WIDE, 1.6), alt=ALT)
def together(c):
    kid(c)
    check("Ben", BEN, 54)
    check("together", LAN + BEN, 90)
    t = tint("accent", 0.78)
    bar(c, [LAN], [str(LAN)], at=(0, 0), unit=U, h=H, fills=[t], math=False)
    bar(c, [LAN, MORE], [str(LAN), str(MORE)], at=(0, -1.0), unit=U, h=H, fills=[t, "white"], math=False)
    for y, name in ((0, "Lan"), (-1.0, "Ben")):
        c.text((-0.15, y + H / 2), name, pos="left")
    xr = BEN * U + 0.15
    c.brace((xr, H), (xr, -1.0), "?", math=False)
