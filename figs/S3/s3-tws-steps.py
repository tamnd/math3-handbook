"""S3, Chapter 11, fig:tws-steps. The eggs of Lan's mother in two steps. Step 1: a bar of 3 equal parts of 6 with a question mark over the whole. Step 2: a bar of the same length with the whole 18 over it, cut into a part of 7 and a part with a question mark, with the names "used" and "remain" under the parts.

Method: bar() of the school kit with one unit for both bars, so the two bars have the same length; the names of the steps are text on the left. The code checks 3 x 6 = 18 = 7 + 11.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import bar, kid

from s3kit import check

U = 0.3
H = 0.6
Y2 = -1.9


ALT = ("Two bars of the same length, one over the other. Step 1: 3 equal parts, each 6, with a brace and a question "
       "mark over the whole. Step 2: 18 over the whole; the bar is cut into a part of 7, labelled used, and a "
       "longer part with a question mark, labelled remain.")


@figure("s3-tws-steps", size=(FULL, 2.4), alt=ALT)
def steps(c):
    kid(c)
    check("bought", 3 * 6, 18)
    check("remain", 18 - 7, 11)
    n1 = bar(c, [6] * 3, ["6"] * 3, at=(0, 0), unit=U, h=H, total="?", math=False)
    n2 = bar(c, [7, 11], ["7", "?"], at=(0, Y2), unit=U, h=H, total="18", math=False)
    check("same length", round(n1, 6), round(n2, 6))
    c.text((-0.25, H / 2), "Step 1", pos="left")
    c.text((-0.25, Y2 + H / 2), "Step 2", pos="left")
    c.text((3.5 * U, Y2 - 0.3), "used", color="muted")
    c.text((12.5 * U, Y2 - 0.3), "remain", color="muted")
