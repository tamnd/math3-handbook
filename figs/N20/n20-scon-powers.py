"""N20, Chapter 12, fig:scon-powers. The exponents a with a^2 < 2 and the line (5 - n)/2.

The program checks that the line is inside the strip for the whole n from 3 to 7 only, and at the ends n = 5 +- 2 sqrt 2 on its sides.
"""

import math

from mhb.figlib import FULL, figure, tint

R2 = math.sqrt(2)


def line(n):
    return (5 - n) / 2


assert [n for n in range(1, 30) if line(n) ** 2 < 2] == [3, 4, 5, 6, 7]
assert abs(line(5 - 2 * R2) - R2) < 1e-12 and abs(line(5 + 2 * R2) + R2) < 1e-12
ALT = ("The horizontal axis is the dimension n from 2 to 9 and the vertical axis is the exponent. A shaded horizontal strip goes from "
       "minus the root of 2 to the root of 2. A falling line crosses it. The dots of the line for n from 3 to 7 are filled and lie in "
       "the strip. The dots for n = 2 above it and for n = 8 and 9 below it are hollow. At n = 7 "
       "two more dots lie in the strip on a dashed vertical line: a above the falling line and b below it.")


@figure("n20-scon-powers", size=(FULL * 0.85, 2.5), aspect="auto", alt=ALT)
def draw(a):
    a.region([(1.5, -R2), (9.3, -R2), (9.3, R2), (1.5, R2)], color="accent", k=0.88)
    a.axes(1.5, 9.3, -2.2, 2.0, xlabel="n", ylabel="", xticks=(3, 4, 5, 6, 8, 9), yticks=(-R2, R2),
           yticklabels=(r"-\sqrt2", r"\sqrt2"), over=0.2, origin=(1.5, 0), zero="")
    a.segment((1.6, line(1.6)), (9.2, line(9.2)), color="ink", width=1.1)
    for n in range(2, 10):
        a.point((n, line(n)), color="ink", hollow=not 3 <= n <= 7)
    a.segment((7, -R2), (7, R2), color="muted", width=0.5, dash="dashed")
    a.point((7, 0.6), "a", pos="right", color="series2")
    a.point((7, -1.24), "b", pos="right", color="series2")
    a.label((3.5, line(3.5)), r"\tfrac{5-n}{2}", pos="above right", gap=3)
