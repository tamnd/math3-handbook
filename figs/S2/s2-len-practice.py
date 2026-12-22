"""S2, Chapter 9, fig:len-practice. Three things on rulers, for an exercise: (a) a pencil from 0 to 6; (b) a straw from 0 to 11; (c) a crayon from 2 to 9.

Method: ruler() of the kit for each row, stacked by hand, from 0 to 12 without the millimetre marks; pencil() and straw() of s2len; the letters on the left. The code checks the lengths 6, 11 and 7.
"""
from mhb.figlib import FULL, figure, tint
from mhb.figlib.school import kid

from s2kit import FILL, check, ruler
from s2len import pencil, straw

ROWS = (("(a)", 0, 6, "pencil"), ("(b)", 0, 11, "straw"), ("(c)", 2, 9, "crayon"))
H = 0.8
STEP = 1.6
U = 0.75


ALT = ("Three rulers from 0 to 12, one under the other, each with a thing lying on it. (a) A pencil from the 0 to "
       "the 6. (b) A straw from the 0 to the 11. (c) A short pencil from the 2 to the 9.")


@figure("s2-len-practice", size=(FULL, 3.2), alt=ALT)
def practice(c):
    kid(c)
    for (name, a, b, kind), want in zip(ROWS, (6, 11, 7)):
        check(name, b - a, want)
    for i, (name, a, b, kind) in enumerate(ROWS):
        y = -i * STEP
        X = ruler(c, 12, at=(0, y), unit=U, h=H, mm=False, size="footnotesize")
        top = y + H + 0.04
        if kind == "straw":
            straw(c, X(a), X(b), top)
        else:
            pencil(c, X(a), X(b), top, h=0.32, fill=tint("accent", 0.35) if kind == "crayon" else FILL)
        c.text((-0.2, y + H / 2), name, pos="left")
