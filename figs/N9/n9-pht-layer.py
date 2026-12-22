"""N9, Chapter 5, fig:pht-layer. The hot layer |x| < 1 at the times 0.1, 1 and 10.

u(x, t) = (erf((x + 1)/sqrt(4t)) - erf((x - 1)/sqrt(4t)))/2 is eq:pht-layer. The program checks the three values at the
center, 0.9747, 0.5205 and 0.1769, and the convolution of the start with the kernel at x = 0.7, t = 1.
"""

import math

from mhb.figlib import WIDE, figure


def u(x, t):
    r = math.sqrt(4 * t)
    return (math.erf((x + 1) / r) - math.erf((x - 1) / r)) / 2


CENTER = {0.1: 0.9747, 1: 0.5205, 10: 0.1769}
for t, v in CENTER.items():
    assert round(u(0, t), 4) == v
N = 2000
mid = sum(math.exp(-(0.7 - (-1 + (2 * j + 1) / N)) ** 2 / 4) for j in range(N)) * 2 / N / math.sqrt(4 * math.pi)
assert abs(mid - u(0.7, 1)) < 1e-6

ALT = ("The start is 1 for x between -1 and 1 and 0 elsewhere. At t = 0.1 the corners are round and the center is at 0.97. "
       "At t = 1 the curve is a bell of the height 0.52, and at t = 10 it is low and wide with the height 0.18.")


@figure("n9-pht-layer", size=(WIDE * 0.95, 2.2), aspect="auto", alt=ALT)
def layer(c):
    c.axes(-6, 6, 0, 1.1, xlabel="x", ylabel="u", xticks=[-4, -2, -1, 1, 2, 4], yticks=[], over=0.1)
    c.path([(-6, 0), (-1, 0), (-1, 1), (1, 1), (1, 0), (6, 0)], color="muted", width=0.5)
    for t, col, at in ((0.1, "series2", 1.05), (1, "series1", 1.75), (10, "series3", 3.6)):
        c.function(lambda x: u(x, t), -6, 6, n=500, color=col, width=1.0)
        c.point((0, u(0, t)), color=col, r=1.5)
        c.label((at, u(at, t)), f"t = {t}", pos="above right", size="footnotesize", color=col, gap=3)
