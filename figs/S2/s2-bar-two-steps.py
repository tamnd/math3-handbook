"""S2, Chapter 8, fig:bar-two-steps. A shop has 400 apples. It sells 125 in the morning and 168 in the afternoon. The bar of the whole 400 is cut into three parts: 125, 168 and the part ? that is left, with the names of the parts under the bar.

Method: bar() of the school kit with the three parts in proportion and the whole over a brace; the names are text under the middle of each part. The code checks 125 + 168 = 293 and 400 - 293 = 107.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import bar, kid

from s2kit import check

PARTS = (125, 168, 107)
U = 0.022


ALT = ("One bar with 400 over a brace on top, cut into three parts: 125 with morning under it, 168 with afternoon "
       "under it, and a question mark with left under it.")


@figure("s2-bar-two-steps", size=(FULL, 1.5), alt=ALT)
def two_steps(c):
    kid(c)
    check("sold", 125 + 168, 293)
    check("left", 400 - 293, PARTS[2])
    check("whole", sum(PARTS), 400)
    bar(c, list(PARTS), ["125", "168", "?"], unit=U, total="400", math=False)
    x = 0
    for p, name in zip(PARTS, ("morning", "afternoon", "left")):
        c.text(((x + p / 2) * U, -0.3), name, size="normalsize", color="muted")
        x += p
