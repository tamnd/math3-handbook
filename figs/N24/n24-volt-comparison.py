"""N24, Chapter 1, fig:volt-comparison. A function v with v <= g + Kv, for g = 1 and k = 1.

The solution of u = 1 + integral of u is u = e^t. The program chooses the gap d(t) = 0.3 (1 - cos 6t) >= 0 and takes the
solution v of v = 1 - d + integral of v, which is v = u - d - integral of e^{t-s} d(s) ds. It checks v <= 1 + Kv <= u.
"""

import math

from mhb.figlib import FULL, figure

W = 6.0


def gap(t):
    return 0.3 * (1 - math.cos(W * t))


def v(t):
    # the integral of e^{t-s} (1 - cos Ws) over (0, t)
    q = math.exp(t) - 1 - (math.exp(t) - math.cos(W * t) + W * math.sin(W * t)) / (1 + W * W)
    return math.exp(t) - gap(t) - 0.3 * q


def simpson(g, b, n=400):
    d = b / n
    return d / 3 * sum((1 if i in (0, n) else 4 if i % 2 else 2) * g(i * d) for i in range(n + 1))


for _i in range(1, 31):
    _t = 0.05 * _i
    _w = 1 + simpson(v, _t)
    assert abs(v(_t) + gap(_t) - _w) < 1e-8
    assert v(_t) <= _w + 1e-12 and _w <= math.exp(_t)

ALT = ("Three curves that start together at the height 1, for times from 0 to 1.5. The highest curve is the exponential "
       "function u. The dashed middle curve is 1 plus the integral of v. The lowest curve v has waves. It touches the "
       "dashed curve at the times 0 and about 1.05 and stays below it.")


@figure("n24-volt-comparison", size=(FULL * 0.72, 2.4), aspect="auto", alt=ALT)
def comparison(c):
    c.axes(0, 1.78, 0, 4.7, xlabel="t", ylabel="", xticks=[0.5, 1, 1.5], yticks=[1, 2, 3, 4], over=0.15)
    c.function(math.exp, 0, 1.5, n=200, color="series1", width=1.3)
    c.function(lambda t: v(t) + gap(t), 0, 1.5, n=200, color="muted", width=1.0, dash="dashed")
    c.function(v, 0, 1.5, n=300, color="series2", width=1.3)
    c.label((1.25, math.exp(1.25)), "u", pos="above left", size="footnotesize", color="series1", gap=3)
    c.label((1.5, v(1.5) + gap(1.5)), "g + Kv", pos="right", size="scriptsize", gap=3)
    c.label((0.55, v(0.55)), "v", pos="below right", size="footnotesize", color="series2", gap=3)
