"""N23, Chapter 13, fig:jkbn-moduli. The first and the second modulus of three functions near 0, over log10 of delta.

The program compares the formulas of the caption with the largest first and second differences on a grid: sqrt(delta) and 2 sqrt(delta) for
sqrt|t|, delta and 2 delta for |t|, and delta ln(2/delta) and 2 ln(1 + sqrt 2) delta for t ln|t|.
"""

import math

from mhb.figlib import FULL, figure

K = 2 * math.log(1 + math.sqrt(2))


def g(t):
    return t * math.log(abs(t)) if t else 0.0


FUNCS = [
    (lambda t: math.sqrt(abs(t)), math.sqrt, lambda d: 2 * math.sqrt(d)),
    (abs, lambda d: d, lambda d: 2 * d),
    (g, lambda d: d * math.log(2 / d), lambda d: K * d),
]
assert abs(K - 1.763) < 5e-4
for _f, _w, _w2 in FUNCS:
    for _d in (0.01, 0.1):
        _c = [-0.2 + _d * k / 200 for k in range(int(80 / _d) + 1)]
        _one = max(abs(_f(t + _d / 2) - _f(t - _d / 2)) for t in _c)
        _two = max(abs(_f(t + _d) + _f(t - _d) - 2 * _f(t)) for t in _c)
        assert abs(_one / _w(_d) - 1) < 1e-3 and abs(_two / _w2(_d) - 1) < 1e-3

ALT = ("Three panels with two rising lines each, over the logarithm of delta from minus 4 to minus 1. (a) A solid line from minus 2 "
       "to minus 0.5 and a dashed parallel line a little above it. (b) A steeper solid line from minus 4 to minus 1 and a dashed "
       "parallel line a little above it. (c) The dashed line is the lower one here. The solid curve is far above it on the left and "
       "comes closer to it on the right.")


@figure("n23-jkbn-moduli", size=(FULL, 2.2), panels=3, share=False, aspect="auto", alt=ALT)
def moduli(*panels):
    for c, (_, w, w2) in zip(panels, FUNCS):
        c.axes(-4, -0.95, -4.1, 0, xlabel="", ylabel="", xticks=[-4, -3, -2, -1], yticks=[-4, -3, -2, -1, 0], over=0.15, zero="",
               origin=(-4, -4.1))
        c.function(lambda u, w=w: math.log10(w(10 ** u)), -4, -1, n=60, color="series1", width=1.3)
        c.function(lambda u, w=w2: math.log10(w(10 ** u)), -4, -1, n=60, color="series2", width=1.1, dash="dashed")
