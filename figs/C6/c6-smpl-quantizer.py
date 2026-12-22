"""C6, Chapter 2, fig:smpl-quantizer. The uniform quantizer with the step Delta = 1, and its error.

Q(x) = floor(x + 1/2). The program checks that the error Q(x) - x stays in (-1/2, 1/2] on a grid, and that its mean
square on the grid is 1/12.
"""

import math

from mhb.figlib import FULL, figure


def q(x):
    return math.floor(x + 0.5)


grid = [-2.5 + (j + 0.5) / 2000 for j in range(10000)]
err = [q(x) - x for x in grid]
assert max(err) <= 0.5 and min(err) > -0.5
assert abs(sum(e * e for e in err) / len(err) - 1 / 12) < 1e-6

ALT = ("Two panels over the interval from -2.5 to 2.5 steps. Left: stairs of height 1 around the thin line y = x. "
       "Right: the error, a saw whose teeth fall from 1/2 to -1/2, with the value 0 at each integer.")


@figure("c6-smpl-quantizer", size=(FULL * 0.9, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def quantizer(left, right):
    left.axes(-2.5, 2.5, -2.5, 2.5, xlabel="x", ylabel="", xticks=[-2, -1, 1, 2],
              xticklabels=[r"-2\Delta", r"-\Delta", r"\Delta", r"2\Delta"], yticks=[-2, -1, 1, 2],
              yticklabels=["", "", r"\Delta", r"2\Delta"], over=0.25, zero="")
    left.construction((-2.5, -2.5), (2.5, 2.5))
    right.axes(-2.5, 2.5, -0.75, 0.75, xlabel="x", ylabel="", xticks=[-2, -1, 0, 1, 2],
               xticklabels=[r"-2\Delta", r"-\Delta", "0", r"\Delta", r"2\Delta"], yticks=[-0.5, 0, 0.5],
               yticklabels=[r"-\frac{\Delta}2", "0", r"\frac{\Delta}2"], over=0.1, zero="", origin=(-2.5, -0.75))
    right.construction((-2.5, 0), (2.5, 0))
    for k in range(-2, 3):
        left.segment((k - 0.5, k), (k + 0.5, k), color="accent", width=1.3)
        right.segment((k - 0.5, 0.5), (k + 0.5, -0.5), color="accent", width=1.2)
        if k < 2:
            left.segment((k + 0.5, k), (k + 0.5, k + 1), color="accent", width=0.4, dash="dotted")
            right.segment((k + 0.5, -0.5), (k + 0.5, 0.5), color="accent", width=0.4, dash="dotted")
    left.caption = "$Q(x)$"
    right.caption = "$Q(x) - x$"
