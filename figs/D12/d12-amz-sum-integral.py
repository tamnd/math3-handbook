"""D12, Chapter 1, fig:amz-sum-integral. The sum of log2 k between two integrals of log2 x.

For k = 1, ..., 8 the rectangle over [k, k + 1] has height log2 k, so the shaded area is log2 8! = 15.30. On that
interval log2(x - 1) <= log2 k <= log2 x, so the rectangles lie between the two curves. The area under log2 x from 1
to 9 is 16.99, and the area under log2(x - 1) from 2 to 9 is the integral of log2 x from 1 to 8, 13.90
(Proposition amz-sum-integral). The program checks the three areas and the order of the curves.
"""

import math

from mhb.figlib import FULL, figure, tint

N = 8
L2E = math.log2(math.e)


def integral(a, b):           # the integral of log2 x from a to b
    return (b * math.log2(b) - b * L2E) - (a * math.log2(a) - a * L2E)


S = sum(math.log2(k) for k in range(1, N + 1))
assert abs(S - math.log2(math.factorial(N))) < 1e-9 and abs(S - 15.30) < 0.01
assert integral(1, N) < S < integral(1, N + 1)
assert abs(integral(1, N + 1) - 16.99) < 0.01 and abs(integral(1, N) - 13.90) < 0.01
for k in range(2, N + 1):
    for t in (0.01, 0.5, 0.99):
        assert math.log2(k + t - 1) <= math.log2(k) <= math.log2(k + t)

ALT = ("The graph of log2 x for x from 1 to 9, and the same graph moved one unit to the right, log2(x - 1) for x "
       "from 2 to 9. Shaded rectangles stand on the intervals from k to k + 1 for k = 2 to 8, with height log2 k. "
       "Each rectangle touches the upper curve at its left end and the lower curve at its right end, so the "
       "rectangles lie between the two curves.")


@figure("d12-amz-sum-integral", size=(FULL * 0.8, 2.3), alt=ALT, aspect="auto")
def sums(c):
    c.axes(0, 9.6, 0, 3.4, xlabel="x", ylabel="", xticks=list(range(1, 10)), yticks=[1, 2, 3], over=0.2)
    for k in range(2, N + 1):
        h = math.log2(k)
        c.polygon([(k, 0), (k + 1, 0), (k + 1, h), (k, h)], fill=tint("muted", 0.8), color="muted", width=0.5)
    c.path([(1 + 8 * t / 200, math.log2(1 + 8 * t / 200)) for t in range(201)], color="series1", width=1.0)
    c.path([(2 + 7 * t / 200, math.log2(1 + 7 * t / 200)) for t in range(201)], color="series2", width=1.0,
           dash="dashed")
    c.label((9, math.log2(9)), r"\log_2 x", pos="right", color="series1")
    c.label((9, math.log2(8)), r"\log_2 (x-1)", pos="below right", color="series2")
