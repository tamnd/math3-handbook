"""N6, Chapter 10, fig:ldiff-cantor. The Cantor function is not absolutely continuous.

c is computed from the ternary digits of x, to 30 digits, exactly when x is a fraction: the digits before the
first 1 are halved to binary digits, and a first digit 1 ends the expansion with a binary 1. C_j is the union of
the 2^j closed intervals left after j stages of removing open middle thirds.

The program checks that C_3 has 8 intervals of total length (2/3)^3, that c rises by 1 in total over the intervals
of C_j for j = 0, ..., 8, and that c is constant on each removed interval of the first three stages.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure


def c(x):
    x = min(max(x, 0), 1)
    if x == 1:
        return x
    total, scale = 0 * x, x ** 0 / 2
    for _ in range(30):
        x *= 3
        d = int(x)
        x -= d
        if d == 1:
            return total + scale
        total += scale * d / 2
        scale /= 2
    return total


def stage(n):
    pieces = [(Fraction(0), Fraction(1))]
    for _ in range(n):
        pieces = [q for a, b in pieces for q in ((a, a + (b - a) / 3), (b - (b - a) / 3, b))]
    return pieces


C3 = stage(3)
assert len(C3) == 8 and sum(b - a for a, b in C3) == Fraction(8, 27)
for j in range(9):
    assert sum(c(b) - c(a) for a, b in stage(j)) == 1
for (_, b), (a, _) in zip(C3, C3[1:]):
    assert c(b) == c(a) == c((a + b) / 2)

ALT = ("Two panels. Left: the Cantor function, a staircase that rises from 0 to 1 on [0, 1] with flat steps over "
       "the removed middle thirds; eight short thick segments on the x axis mark the intervals of the third stage "
       "of the Cantor set. Right: for j from 0 to 8, dots at the total length (2/3) to the power j, which falls "
       "towards 0, and dots at height 1 for the total rise of the function over the same intervals.")


@figure("n6-ldiff-cantor", size=(FULL, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def cantor(a, b):
    a.axes(0, 1.05, 0, 1.05, xlabel="x", ylabel="", xticks=[1], yticks=[0.5, 1], over=0.08)
    a.path([(k / 3 ** 7, c(k / 3 ** 7)) for k in range(3 ** 7 + 1)], color="ink", width=0.9)
    for lo, hi in C3:
        a.segment((float(lo), 0), (float(hi), 0), color="accent", width=3.0)
    a.caption = r"$c$ and $C_3$"
    b.axes(0, 8.4, 0, 1.12, xlabel="j", ylabel="", xticks=[2, 4, 6, 8], yticks=[0.5, 1], over=0.3)
    b.path([(j, 1) for j in range(9)], color="ink", width=0.6, dash="dashed")
    b.path([(j, (2 / 3) ** j) for j in range(9)], color="accent", width=0.6, dash="dashed")
    for j in range(9):
        b.point((j, 1), color="ink")
        b.point((j, (2 / 3) ** j), color="accent")
    b.caption = r"$(2/3)^j$ and $1$"
