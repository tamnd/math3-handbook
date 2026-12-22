"""S2, Chapter 5, fig:break-opening. (a) Lan's 52 sticks: 5 bundles of ten and 2 loose sticks. (b) Lan opens one bundle: now there are 4 bundles and 12 loose sticks, 10 of them new (white).

Method: bundle() and stick() of the kit; in (b) the last 10 loose sticks are white. The code checks that both panels hold 52 sticks.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2kit import FILL, bundle, check, stick


def sticks(c, bundles, loose, new=0):
    x, n = 0.0, 0
    for _ in range(bundles):
        x += bundle(c, x, 0.0, 1.8) + 0.22
        n += 10
    x += 0.1
    for k in range(loose):
        stick(c, x + k * 0.22, 0.0, 1.8, fill="white" if k >= loose - new else FILL)
        n += 1
    return n


ALT = ("(a) 52 sticks: 5 bundles of ten, each tied with a band, and 2 loose sticks. (b) One bundle opened: 4 "
       "bundles and 12 loose sticks, of which 10 are white.")


@figure("s2-break-opening", size=(FULL, 1.7), panels=2, ratios=(1, 1.2), alt=ALT)
def opening(a, b):
    kid(a)
    kid(b)
    check("sticks in (a)", sticks(a, 5, 2), 52)
    a.caption = "52 sticks"
    check("sticks in (b)", sticks(b, 4, 12, new=10), 52)
    b.caption = "one bundle opened"
