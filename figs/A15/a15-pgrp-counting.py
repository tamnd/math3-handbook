"""A15, Chapter 2, fig:pgrp-counting. The exponent s(m - s) in the count of Higman for n = 30, for each number r of generators."""

from mhb.figlib import FULL, figure

N = 30


def e(r):
    s = N - r
    return s * (r * (r + 1) / 2 - s)


R = [r for r in range(1, N + 1) if N - r <= r * (r + 1) // 2]
assert R == list(range(7, 31))
BEST = max(R, key=e)
assert BEST == 20 and e(20) == 2000 == 2 * N**3 / 27 and (e(19), e(21), e(30)) == (1969, 1998, 0)
K = 1 / 160     # the height of the picture for one unit of the exponent

ALT = ("Points for r from 7 to 30 with the number r on the horizontal axis and the exponent on the vertical axis. The exponent grows from "
       "115 at r = 7 to 2000 at r = 20, where a dashed line goes down to the axis, and then falls to 0 at r = 30.")


@figure("a15-pgrp-counting", size=(FULL, 2.5), alt=ALT)
def counting(c):
    ys = [500, 1000, 1500, 2000]
    c.axes(0, 30, 0, 2000 * K, xlabel="r", ylabel="s(m - s)", xticks=[5, 10, 15, 20, 25, 30], yticks=[K * y for y in ys],
           yticklabels=[str(y) for y in ys], grid=True, over=1)
    c.segment((BEST, 0), (BEST, K * e(BEST)), color="accent", dash="dashed", width=0.8)
    for r in R:
        c.point((r, K * e(r)), r=2.6 if r == BEST else 1.6, color="accent" if r == BEST else "ink")
