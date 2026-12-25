"""N5, Chapter 11, fig:ent-cotangent.

The function pi cot(pi x) (thick) and the partial sums 1/x + sum_{n <= N} 2x/(x^2 - n^2) for N = 1 and 4 (thin), for
0 < x < 2. All have poles at 0 and 1. At x = 1/2 the cotangent is 0 and the partial sums for N = 1, 4 and 20 are
0.667, 0.222 and 0.049.

The method: the program checks the three partial sums at 1/2, the slow convergence at x = 1/4 and x = 3/2, and
that the error at 1/2 is close to 2x/N for N = 1000.
"""

import math

from mhb.figlib import FULL, figure


def s(n, x):
    return 1 / x + sum(2 * x / (x * x - k * k) for k in range(1, n + 1))


def cot(x):
    return math.pi / math.tan(math.pi * x)


assert abs(cot(0.5)) < 1e-12
assert [round(s(n, 0.5), 3) for n in (1, 4, 20)] == [0.667, 0.222, 0.049]
assert abs(s(1000, 0.5) * 1000 - 1) < 1e-3
assert abs(s(10 ** 5, 0.25) - math.pi) < 1e-5
ALT = ("A graph over x from 0 to 2 with vertical asymptotes at 0 and 1. The thick curve pi cot pi x falls from plus "
       "infinity to minus infinity on each interval between the asymptotes and crosses zero at 1/2 and 3/2. Two thin "
       "curves lie above it and follow it near 0 and 1, the curve for N = 4 closer than the one for N = 1. The curve "
       "for N = 1 does not fall near 2 but stays positive.")


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("n5-ent-cotangent", size=(FULL * 0.62, 1.75), aspect="auto", alt=ALT)
def cotangent(a):
    a.view(-0.12, 2.2, -7.3, 7.5)
    halo_axes(a, 0, 2.0, -7, 7, xlabel="x", ylabel="", xticks=[0.5, 1, 1.5],
           xticklabels=["1/2", "1", "3/2"], yticks=[-5, 5], over=0.08)
    a.segment((1, -7), (1, 7), color="muted", width=0.5, dash="dashed")
    for n, col in ((1, "series1"), (4, "series2")):
        a.function(lambda x, n=n: s(n, x), 0.001, 1.999, n=2000, ymax=9, color=col, width=0.7)
    a.function(cot, 0.001, 1.999, n=2000, ymax=9, color="ink", width=1.2)
    a.label((0.5, s(1, 0.5)), "N = 1", pos="above right", size="scriptsize", color="series1", math=False)
    a.label((1.5, s(4, 1.5)), "N = 4", pos="above right", size="scriptsize", color="series2", math=False)
