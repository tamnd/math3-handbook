"""C8, Chapter 3, fig:varp-bump. The proof of the fundamental lemma.

f(t) = 1.4 + 0.35 cos(1.8 (t - 2.6)) - 0.35 t + 0.6 sin(1.5 t), t0 = 1.2 and the bump beta with values in [0, 1],
equal to 1 for |t - t0| <= 0.25 and to 0 for |t - t0| >= 0.5, built from exp(-1/x). The program asserts that f stays
above f(t0)/2 on the support of the bump, that f changes sign on [0, 4], and that the integral of f beta is positive
and at least f(t0)/2 times the length of the flat part.
"""

import math

from mhb.figlib import figure, style

T0, R = 1.2, 0.5


def f(t):
    return 1.4 + 0.35 * math.cos(1.8 * (t - 2.6)) - 0.35 * t + 0.6 * math.sin(1.5 * t)


def e(x):
    return math.exp(-1 / x) if x > 0 else 0.0


def beta(t):
    d = abs(t - T0) / R
    return e(1 - d) / (e(1 - d) + e(d - 0.5))


H = f(T0) / 2
assert all(f(T0 + R * (k / 200 - 1)) > H for k in range(401))
assert min(f(k / 100) for k in range(401)) < 0
assert beta(T0) == 1 and beta(T0 + 0.25) == 1 and beta(T0 + 0.5) == 0 and beta(T0 - 0.51) == 0
INT = sum(f(k / 1000) * beta(k / 1000) for k in range(4001)) / 1000
assert INT > H * R > 0

TS = [k / 100 for k in range(401)]
ALT = ("The graph of a function f that is positive near a point t0 and negative further to the right. A dashed level "
       "line marks half of the value at t0. Over an interval around t0, where f is above this line, a smooth bump "
       "rises from zero to one and falls back to zero.")


@figure("c8-varp-bump", size=(4.7, 2.6), aspect="auto", alt=ALT)
def bump(c):
    c.axes(0, 4.1, -0.75, 2.1, xlabel="t", ylabel="", xticks=(), yticks=(), over=0.12, zero="")
    c.region([(t, beta(t)) for t in TS if abs(t - T0) <= R], color="series2", k=0.8)
    c.segment((0, H), (2.9, H), color="muted", width=style.CTRL, dash="dashed")
    c.curve([(t, f(t)) for t in TS], color="series1")
    c.curve([(t, beta(t)) for t in TS], color="series2")
    c.segment((T0, 0), (T0, f(T0)), color="muted", width=style.CTRL, dash="dashed")
    c.point((T0, f(T0)), "f(t_0)", pos="above", color="ink", size="footnotesize")
    c.point((T0, 0), "t_0", pos="below", color="ink", size="footnotesize")
    c.label((0, H), r"\tfrac12 f(t_0)", pos="left", size="footnotesize")
    c.label((2.35, f(2.35)), "f", pos="above right", color="series1")
    c.label((T0 + 0.43, 0.3), r"\beta", pos="right", color="series2", gap=3)
