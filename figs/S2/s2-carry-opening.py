"""S2, Chapter 4, fig:carry-opening. (a) Ben's 47 sticks and Kim's 26 sticks put together: 6 bundles of ten and 13 loose sticks. (b) Ben puts a band round ten loose sticks: 7 bundles, the new one white, and 3 loose sticks.

Method: bundle() and stick() of the kit, at the same size in both panels and over the same width. The code checks that both panels hold 73 sticks, and that 47 + 26 = 73.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2kit import FILL, bundle, check, stick

H = 1.8
STEP = 0.22


def sticks(c, bundles, loose, new=0):
    x, n = 0.0, 0
    for i in range(bundles):
        x += bundle(c, x, 0.0, H, fill="white" if i >= bundles - new else FILL) + STEP
        n += 10
    x += 0.1
    for k in range(loose):
        stick(c, x + k * STEP, 0.0, H)
        n += 1
    return n


ALT = ("(a) 6 bundles of ten sticks, each tied with a band, and 13 loose sticks. (b) 7 bundles, the last one white, "
       "and 3 loose sticks.")


@figure("s2-carry-opening", size=(FULL, 1.7), panels=2, ratios=(1.25, 1), alt=ALT)
def opening(a, b):
    kid(a)
    kid(b)
    check("the sum", 47 + 26, 73)
    check("sticks in (a)", sticks(a, 6, 13), 73)
    a.caption = "6 bundles, 13 loose sticks"
    check("sticks in (b)", sticks(b, 7, 3, new=1), 73)
    b.caption = "7 bundles, 3 loose sticks"
