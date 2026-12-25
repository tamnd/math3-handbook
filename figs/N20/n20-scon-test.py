"""N20, Chapter 12, fig:scon-test. The line n - 2 and the parabola (n - 3)^2 / 4 of the stability test.

The program checks that they meet at n = 5 +- 2 sqrt 2 and that the line is above the parabola for the whole n from 3 to 7 only.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def left(n):
    return n - 2


def right(n):
    return (n - 3) ** 2 / 4


R = 5 + 2 * math.sqrt(2)
assert abs(left(R) - right(R)) < 1e-12 and abs(R - 7.83) < 5e-3
assert [n for n in range(2, 40) if left(n) > right(n)] == [3, 4, 5, 6, 7]
ALT = ("The horizontal axis is the dimension n from 3 to 10. A straight line has dots at the heights 1 to 8, and a parabola starts at 0 "
       "and has dots at the whole n. The line is higher for n up to 7. They cross at 7.83, marked by a dashed line, and from n = 8 on "
       "the parabola is higher.")


@figure("n20-scon-test", size=(FULL * 0.85, 2.7), aspect="auto", alt=ALT)
def draw(a):
    a.axes(2.5, 10, 0, 12.5, xlabel="n", ylabel="", xticks=range(3, 11), yticks=(5, 10), over=0.25, origin=(2.5, 0), zero="")
    n = np.linspace(3, 10, 141)
    a.segment((R, 0), (R, left(R)), color="muted", width=0.5, dash="dashed")
    a.path(np.stack([n, left(n)], axis=1), color="series1", width=1.4)
    a.path(np.stack([n, right(n)], axis=1), color="series2", width=1.4)
    for k in range(3, 11):
        a.point((k, left(k)), color="series1")
        a.point((k, right(k)), color="series2")
    a.label((4.5, 2.5), r"n - 2", pos="above left", color="series1", gap=4)
    a.label((9.5, right(9.5)), r"\tfrac{(n-3)^2}{4}", pos="left", color="series2", gap=7)
    a.label((R, 1.6), r"5 + 2\sqrt2", pos="right", color="muted", gap=4)
