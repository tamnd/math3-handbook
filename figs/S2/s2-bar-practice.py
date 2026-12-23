"""S2, Chapter 8, fig:bar-practice. Three bar models for an exercise that matches each bar to a story: (a) the parts 248 and 315 with the whole ?; (b) the whole 600 with the parts 275 and ?; (c) two bars, 410 and 285, with the difference ?.

Method: bar() and compare_bars() of the school kit, one per panel, in proportion inside the panel; a frame of the same size in each panel keeps the bars at one scale of drawing. The code checks the answers 563, 325 and 125.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import bar, compare_bars, kid

from s2kit import check

W = 3.4


ALT = ("Three bar models side by side. (a) A bar cut into 248 and 315, with a question mark over the brace on top. "
       "(b) A bar with 600 over the brace, cut into 275 and a question mark. (c) A bar of 410 over a shorter bar of "
       "285, whose dashed end has a brace and a question mark.")


@figure("s2-bar-practice", size=(FULL, 1.45), panels=3, alt=ALT)
def practice(a, b, d):
    check("a", 248 + 315, 563)
    check("b", 600 - 275, 325)
    check("c", 410 - 285, 125)
    for c in (a, b, d):
        kid(c)
        c.path([(-0.2, -1.4), (W + 0.2, 1.3)], color=None)
    bar(a, [248, 315], ["248", "315"], at=(0, -0.45), unit=W / 563, total="?", math=False)
    bar(b, [275, 325], ["275", "?"], at=(0, -0.45), unit=W / 600, total="600", math=False)
    compare_bars(d, 410, 285, "410", "285", diff="?", at=(0, 0.25), unit=W / 410, h=0.5, math=False)
