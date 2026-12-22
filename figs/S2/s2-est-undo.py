"""S2, Chapter 7, fig:est-undo. Undo a step to check it: (a) 604 - 278 = 326, and 326 + 278 brings back 604; (b) 468 + 357 = 825, and 825 - 357 brings back 468.

Method: one canvas; for each row three rounded boxes with the numbers and two arrows with the steps over them, the undo step in the accent; the rows are stacked by hand and labelled (a) and (b). The code checks both steps of both rows.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2kit import check

BW, BH = 1.0, 0.6
XS = (0.0, 2.3, 4.6)


def row(c, y, nums, steps, name):
    for x, n in zip(XS, nums):
        c.rounded_rect(x, y, x + BW, y + BH, 0.1, color="ink", width=0.8, fill="white")
        c.text((x + BW / 2, y + BH / 2), str(n), size="large")
    for k, (s, col) in enumerate(zip(steps, ("ink", "accent"))):
        xa, xb = XS[k] + BW + 0.1, XS[k + 1] - 0.1
        c.path([(xa, y + BH / 2), (xb, y + BH / 2)], color=col, width=1.0, arrow="->")
        c.label(((xa + xb) / 2, y + BH / 2 + 0.05), s, pos="above", size="normalsize", color=col)
    c.label((XS[2] + BW + 0.15, y + BH / 2), name, pos="right", math=False)


ALT = ("Two rows of three boxes joined by arrows. (a) 604, an arrow −278 to 326, then a coloured arrow +278 back to "
       "604. (b) 468, an arrow +357 to 825, then a coloured arrow −357 back to 468.")


@figure("s2-est-undo", size=(FULL, 1.9), alt=ALT)
def undo(c):
    kid(c)
    check("(a) step", 604 - 278, 326)
    check("(a) undo", 326 + 278, 604)
    row(c, 1.25, (604, 326, 604), ("-278", "+278"), "(a)")
    check("(b) step", 468 + 357, 825)
    check("(b) undo", 825 - 357, 468)
    row(c, 0.0, (468, 825, 468), ("+357", "-357"), "(b)")
