"""S2, Chapter 8, fig:bar-opening. The story "Lan has 52 cards. That is 17 more than Ben has. How many cards does Ben have?": (a) Lan and Ben, with 52 and ? cards; (b) the bar model: Lan's bar 52 is longer, Ben's bar ? is shorter, and the difference 17 is the dashed end under a brace.

Method: child() of the kit for (a); compare_bars() of the school kit for (b), in proportion to 52 and 35. The code checks that Ben's 35 and the 17 make Lan's 52.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import compare_bars, kid

from s2kit import check, child

LAN, MORE = 52, 17
BEN = LAN - MORE
U = 0.11


ALT = ("(a) The story: Lan, with two buns, and Ben, in a cap, stand side by side; under Lan is written 52 cards and "
       "under Ben ? cards. (b) The bar model: Lan's bar shows 52 and is longer; Ben's bar below has a question "
       "mark, and a dashed box after it, with a brace under it, shows 17.")


@figure("s2-bar-opening", size=(FULL, 1.9), panels=2, ratios=(0.75, 1.25), alt=ALT)
def opening(a, b):
    kid(a)
    kid(b)
    check("Ben", BEN + MORE, LAN)
    for x, name, n in ((0, "Lan", str(LAN)), (2.2, "Ben", "?")):
        child(a, x, 0, name, s=1.5)
        a.text((x, -0.85), f"{n} cards", size="large")
    a.path([(-0.9, -1.1), (3.1, 2.3)], color=None)
    a.caption = "the story"
    compare_bars(b, LAN, BEN, str(LAN), "?", names=("Lan", "Ben"), diff=str(MORE), unit=U, math=False)
    b.path([(-1.2, -1.9), (LAN * U + 0.2, 0.9)], color=None)
    b.caption = "the bar model"
