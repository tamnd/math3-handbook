"""S2, Chapter 8, fig:bar-game. Three cards of the game Story maker: (a) a bar of the whole 90 with the parts 35 and ?; (b) two bars, 70 and 45, with the difference ?; (c) a bar of the whole 60 with the parts ? and 25.

Method: a rounded card in each panel; bar() and compare_bars() of the school kit inside it, in proportion. A frame of the same size in each panel keeps the cards alike. The code checks the three answers 55, 25 and 35.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import bar, compare_bars, kid

from s2kit import check

W = 3.4


def card(c):
    c.rounded_rect(-0.3, -1.45, W + 0.3, 1.35, 0.15, color="ink", width=0.6, fill="white")


ALT = ("Three cards side by side. (a) A bar with 90 over a brace, cut into 35 and a question mark. (b) A bar of 70 "
       "over a shorter bar of 45, whose dashed end has a brace and a question mark. (c) A bar with 60 over a brace, "
       "cut into a question mark and 25.")


@figure("s2-bar-game", size=(FULL, 1.55), panels=3, alt=ALT)
def game(a, b, d):
    check("a", 90 - 35, 55)
    check("b", 70 - 45, 25)
    check("c", 60 - 25, 35)
    for c in (a, b, d):
        kid(c)
        card(c)
    bar(a, [35, 55], ["35", "?"], at=(0, -0.45), unit=W / 90, total="90", math=False)
    compare_bars(b, 70, 45, "70", "45", diff="?", at=(0, 0.25), unit=W / 70, h=0.5, math=False)
    bar(d, [35, 25], ["?", "25"], at=(0, -0.45), unit=W / 60, total="60", math=False)
