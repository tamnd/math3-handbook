"""N13, Chapter 7, fig:hbm-chain. A square in its doubles, and the means of log|x| over the squares.

The mean of log|x| over the square with the center 0 and the side 1 in the plane is pi/4 - 3/2 - log(2)/2, and each
doubling adds log 2. The program checks the first mean by the midpoint rule and the others by scaling.
"""

import math

from mhb.figlib import FULL, figure

M0 = math.pi / 4 - 1.5 - math.log(2) / 2
N = 1000


def mean(side):
    h = side / 2 / N
    return sum(0.5 * math.log(((i + 0.5) * h) ** 2 + ((j + 0.5) * h) ** 2) for i in range(N) for j in range(N)) / N ** 2


assert abs(mean(1) - M0) < 1e-5
assert abs(mean(8) - M0 - 3 * math.log(2)) < 1e-5

ALT = ("Left: three squares with the same center, named Q, 2Q and 4Q. Right: seven points for j from 0 to 6 on a straight line "
       "that rises from -1.06 to 3.10.")


@figure("n13-hbm-chain", size=(FULL * 0.95, 2.1), panels=2, share=False, aspect="auto", ratios=(1, 1.7), alt=ALT)
def chain(left, right):
    left.aspect = "equal"
    left.view(-2.1, 2.1, -2.1, 2.1)
    for s, tex, k in ((2, "4Q", 0.94), (1, "2Q", 0.86), (0.5, "Q", 0.74)):
        sq = [(-s, -s), (s, -s), (s, s), (-s, s)]
        left.region(sq, color="ink", k=k)
        left.polygon(sq, color="ink", width=0.8)
        left.label((-s, s), tex, pos="below right", size="scriptsize", gap=2)
    left.caption = r"$Q$, $2Q$ and $4Q$"
    right.axes(0, 6.3, -1.4, 3.6, xlabel="j", ylabel="", xticks=[2, 3, 4, 5, 6], yticks=[-1, 1, 2, 3], over=0.3)
    right.path([(j, M0 + j * math.log(2)) for j in (0, 6)], color="muted", width=0.8, dash="dashed")
    for j in range(7):
        right.point((j, M0 + j * math.log(2)), color="accent", r=2.0)
    right.caption = r"mean of $\log|x|$ over $2^j Q$"
