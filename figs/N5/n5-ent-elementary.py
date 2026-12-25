"""N5, Chapter 11, fig:ent-elementary.

The values |1 - E_p(x)| for p = 0, 1, 2 and -1 <= x <= 1 on a logarithmic scale (solid), with the bounds |x|^{p+1}
(dashed). At x = 1/2 the values are 0.5, 0.176 and 0.066 against the bounds 0.5, 0.25 and 0.125. At x = 1 all values
and bounds are 1.

The method: the program checks the bound |1 - E_p(x)| <= |x|^{p+1} on a grid, and the rounded values at 1/2 and 1.
"""

import math

from mhb.figlib import FULL, figure


def e(p, x):
    return (1 - x) * math.exp(sum(x ** k / k for k in range(1, p + 1)))


def gap(p, x):
    return abs(1 - e(p, x))


for p in range(3):
    for i in range(-200, 201):
        x = i / 200
        assert gap(p, x) <= abs(x) ** (p + 1) + 1e-12
    assert abs(gap(p, 1.0) - 1) < 1e-12
assert [round(gap(p, 0.5), 3) for p in range(3)] == [0.5, 0.176, 0.066]
assert [0.5 ** (p + 1) for p in range(3)] == [0.5, 0.25, 0.125]
LO = -4.0
ALT = ("A graph over x from -1 to 1 with a logarithmic vertical scale from 1e-4 to 1. Three solid curves dip towards "
       "0 at x = 0, more steeply for larger p, and all reach 1 at x = 1. Two dashed curves, the powers |x|^2 and "
       "|x|^3, lie above the solid curves for p = 1 and p = 2; for p = 0 the solid curve is |x| itself.")


def logf(f):
    def g(x):
        v = f(x)
        return math.log10(v) if v > 1e-6 else math.nan
    return g


@figure("n5-ent-elementary", size=(FULL * 0.6, 1.8), aspect="auto", alt=ALT)
def elementary(a):
    a.view(-1.15, 1.3, LO, 0.55)
    a.axes(-1, 1, LO, 0.3, xlabel="x", ylabel="", xticks=[-0.5, 0, 0.5, 1], yticks=[-4, -3, -2, -1, 0],
           yticklabels=["10^{-4}", "10^{-3}", "10^{-2}", "10^{-1}", "1"], origin=(-1, LO), over=0.12)
    for p, col in zip(range(3), ("series1", "series2", "series3")):
        a.function(logf(lambda x, p=p: abs(x) ** (p + 1)), -1, 1, n=801, color=col, width=0.7, dash="dashed")
        a.function(logf(lambda x, p=p: gap(p, x)), -1, 1, n=801, color=col, width=1.0)
    for p, col in zip(range(3), ("series1", "series2", "series3")):
        a.segment((0.55, -2.4 - 0.5 * p), (0.68, -2.4 - 0.5 * p), color=col, width=1.0)
        a.label((0.68, -2.4 - 0.5 * p), f"p = {p}", pos="right", size="scriptsize", color=col, math=False)
