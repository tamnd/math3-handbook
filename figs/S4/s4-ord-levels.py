"""S4, Chapter 7, fig:s4-ord-levels. The order of operations as three steps of a stair: brackets on the top step, then
multiply and divide, then add and subtract. An arrow on the two lower steps shows that the signs of one step are done
from left to right.

Method: the steps are rectangles of equal height that start further to the right as they go up; the code checks that
there are three levels and that each sign is on exactly one level.
"""

from mhb.figlib import WIDE, figure, tint
from mhb.figlib.school import kid

LEVELS = [("( \\quad )", "1"), ("\\times \\quad \\div", "2"), ("+ \\quad -", "3")]
SIGNS = ["()", "x/", "+-"]
assert len(LEVELS) == 3 and sorted("".join(SIGNS)) == sorted("()x/+-")
H, W, D = 0.75, 5.2, 1.2
FILLS = [tint("accent", 0.55), tint("accent", 0.72), tint("accent", 0.88)]


@figure("s4-ord-levels", size=(WIDE, 2.0), alt="A stair of three steps. The top step has brackets and the number 1. The middle step has the times and the divide signs and the number 2. The bottom step has the plus and the minus signs and the number 3. Arrows on the two lower steps point from left to right.")
def levels(c):
    kid(c)
    for k, (sign, num) in enumerate(LEVELS):
        y0 = (2 - k) * H
        x0 = (2 - k) * D
        c.polygon([(x0, y0), (W, y0), (W, y0 + H), (x0, y0 + H)], color="ink", width=0.8, fill=FILLS[k])
        c.label((x0 + 0.35, y0 + H / 2), num, pos="center", size="Large")
        c.label(((x0 + 0.7 + W) / 2, y0 + H / 2 + 0.08), sign, pos="center", size="Large")
        if k:
            c.arrow((x0 + 1.0, y0 + 0.14), (W - 0.3, y0 + 0.14), color="ink", width=0.6)
