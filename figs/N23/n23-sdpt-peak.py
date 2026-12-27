"""N23, Chapter 6, fig:sdpt-peak. The functions (1 - t^2)^n, and the same functions of s = sqrt(n) t.

The program checks the integrals of the table in Section 6.1 with the rule of Simpson, the bound (1 - s^2/n)^n <= e^(-s^2),
and that the difference of the two sides falls with n.
"""

import math

from mhb.figlib import FULL, figure


def f(t, n):
    return (1 - t * t) ** n if abs(t) < 1 else 0.0


def simpson(g, a, b, m=4000):
    h = (b - a) / m
    return h / 3 * (g(a) + g(b) + 4 * sum(g(a + k * h) for k in range(1, m, 2)) + 2 * sum(g(a + k * h) for k in range(2, m, 2)))


for _n, _i, _part in ((10, 0.540520, 0.9991), (100, 0.176584, 0.9959), (1000, 0.0560289, 0.9954)):
    _v = simpson(lambda t, n=_n: f(t, n), -1, 1)
    assert abs(_v - _i) < 1e-6
    _r = 2 / math.sqrt(_n)
    assert abs(simpson(lambda t, n=_n: f(t, n), -_r, _r) / _v - _part) < 1e-4
_gap = []
for _n in (2, 10, 100):
    _d = [math.exp(-s * s / 1e4) - f(s / 100 / math.sqrt(_n), _n) for s in range(301)]
    assert min(_d) >= -1e-15
    _gap.append(max(_d))
assert _gap[0] > _gap[1] > _gap[2]

ALT = ("Left: three curves on the interval from -1 to 1, all with the value 1 at 0. The first is a wide bell, the second is "
       "about three times narrower, and the third is a thin peak. Right: three bells with the variable s from -3 to 3. "
       "The curve for n = 10 is close to the dashed limit curve, and the curve for n = 2 is a little below it.")


@figure("n23-sdpt-peak", size=(FULL, 2.1), aspect="auto", alt=ALT, panels=2)
def peak(left, right):
    left.axes(-1, 1, 0, 1.05, xlabel="t", ylabel="", xticks=[-1, 1], yticks=[1], over=0.06, zero="0")
    for n, col, at in ((10, "series1", None), (100, "series2", (0.32, 0.88)), (1000, "series3", (-0.32, 0.88))):
        left.function(lambda t, n=n: f(t, n), -1, 1, n=400, color=col, width=1.2)
        if at:
            t = math.copysign(math.sqrt(1 - 0.6 ** (1 / n)), at[0])
            left.segment((t, 0.6), at, color=col, width=0.5)
            left.label(at, f"n = {n}", pos="right" if t > 0 else "left", size="scriptsize", color=col, gap=2)
    left.label((0.36, f(0.36, 10)), "n = 10", pos="right", size="scriptsize", color="series1", gap=5)
    right.axes(-3, 3, 0, 1.05, xlabel="s", ylabel="", xticks=[-2, -1, 1, 2], yticks=[], over=0.12, zero="0")
    right.label((0, 1), "1", pos="above left", size="scriptsize", gap=5)
    for n, col in ((2, "series4"), (10, "series1")):
        r = min(3.0, math.sqrt(n))
        right.function(lambda s, n=n: f(s / math.sqrt(n), n), -r, r, n=300, color=col, width=1.2)
    right.label((-0.95, f(0.95 / math.sqrt(2), 2)), "n = 2", pos="right", size="scriptsize", color="series4", gap=5)
    right.segment((-1.3, f(1.3 / math.sqrt(10), 10)), (-1.75, 0.45), color="series1", width=0.5)
    right.label((-1.75, 0.45), "n = 10", pos="left", size="scriptsize", color="series1", gap=2)
    right.function(lambda s: math.exp(-s * s), -3, 3, n=300, color="ink", width=0.9, dash="dashed")
    right.label((0.75, math.exp(-0.5625)), "e^{-s^2}", pos="right", size="scriptsize", gap=4)
