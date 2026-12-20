"""D4, Chapter 2, fig:altr-codes. Lower and upper bounds for binary codes of length 20.

V(n, r) is the number of words at Hamming distance at most r from a fixed word. The lower points are log2 of the
deletion bound 2^19 / V(20, d - 1), the upper points log2 of the Hamming bound 2^20 / V(20, floor((d - 1)/2)), for
1 <= d <= 10. The method: the program computes V exactly, checks that the deletion bound is below the Hamming bound
for each d, and that the deletion bound is at least 1 up to d = 10.
"""

import math

from mhb.figlib import WIDE, figure, style

N = 20
DS = range(1, 11)


def ball(n, r):
    return sum(math.comb(n, i) for i in range(r + 1))


LOW = [(d, N - 1 - math.log2(ball(N, d - 1))) for d in DS]
HIGH = [(d, N - math.log2(ball(N, (d - 1) // 2))) for d in DS]
assert all(lo[1] < hi[1] for lo, hi in zip(LOW, HIGH))
assert all(lo[1] >= 0 for lo in LOW) and LOW[-1][1] < 1

ALT = ("A plot against the minimum distance d from 1 to 10 of two rows of dots joined by lines. The upper row, the "
       "Hamming bound, falls in steps from 20 to about 7.4. The lower row, the deletion bound, falls from 19 to "
       "about 0.3.")


@figure("d4-altr-codes", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def codes(c):
    c.axes(0, 10.6, 0, 21, xlabel="d", ylabel="", xticks=list(DS), yticks=[5, 10, 15, 20])
    c.curve(LOW)
    c.curve(HIGH, color="muted", width=style.VECTOR, dash="dashed")
    for p in LOW:
        c.point(p, color="accent", r=1.8)
    for p in HIGH:
        c.point(p, color="muted", r=1.8)
    c.label(LOW[3], "2^{19}/V(20, d - 1)", pos="above right", size="footnotesize", color="accent")
    c.label(HIGH[6], r"2^{20}/V(20, \lfloor (d - 1)/2 \rfloor)", pos="above right", size="footnotesize",
            color="muted")
