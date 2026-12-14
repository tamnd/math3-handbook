"""N1, Chapter 1, fig:reals-triangle-inequality. The triangle inequality on a line.

Each number is a step from 0. (a) x = 3 and y = 2: the step y starts where x ends, the sum 5 is the full length of
the two steps. (b) x = 5 and y = -2: y goes back, the sum is 3 while |x| + |y| = 7. The method: the program checks
the two sides of the inequality for both pairs.
"""

from mhb.figlib import FULL, figure, style

PAIRS = [(3, 2), (5, -2)]
assert abs(3 + 2) == abs(3) + abs(2)
assert abs(5 - 2) < abs(5) + abs(-2) == 7

ALT = ("Two number lines with arrows above them. On the first, an arrow from 0 to 3 is labelled x and an arrow from "
       "3 to 5 is labelled y; below them an arrow from 0 to 5 is labelled x + y. On the second, an arrow from 0 to 5 "
       "is labelled x, an arrow from 5 back to 3 is labelled y, and the arrow for x + y goes from 0 to 3 only.")


@figure("n1-triangle-inequality", size=(FULL, 1.3), panels=2, alt=ALT)
def triangle(a, b):
    for c, (x, y) in zip((a, b), PAIRS, strict=True):
        c.number_line(-1, 6)
        c.arrow((0, 0.45), (x, 0.45), label="x", pos="above", at=0.5)
        c.arrow((x, 0.9), (x + y, 0.9), label="y", pos="above", at=0.5)
        c.helper((x, 0.45), (x, 0.9))
        c.arrow((0, -0.75), (x + y, -0.75), color="accent", width=style.CURVE, label="x + y", pos="below", at=0.5)
    a.caption = r"$\lvert x + y \rvert = 5 = \lvert x \rvert + \lvert y \rvert$"
    b.caption = r"$\lvert x + y \rvert = 3 < 7$"
