"""C13, Chapter 2, fig:rvgn-ziggurat. The ziggurat with N = 8 layers for f(x) = exp(-x^2/2), as in Example
ex:rvgn-ziggurat-8. The layer i >= 1 is [0, x_i] x [f(x_i), f(x_{i-1})]; its part left of x_{i-1} (light) lies under
the curve and is accepted at once. The base is the rectangle [0, r] x [0, f(r)] (light) and the tail under f beyond
r (dark). The table comes from the equations eq:rvgn-ziggurat-layers, with r found by bisection on
f(x_1) + v/x_1 = 1, as in examples/C13/rng/ziggurat.go. Checked: r = 2.338371698247253 and v = 0.1761736401187775
to 1e-9; every layer has the area v; x_1 (1 - f(x_1)) = 0.17617."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

import math  # noqa: E402

NL = 8


def f(x):
    return math.exp(-x * x / 2)


def finv(y):
    return math.sqrt(-2 * math.log(y))


def tail(r):
    return math.sqrt(math.pi / 2) * math.erfc(r / math.sqrt(2))


def table(r):
    """The right ends x_0..x_{N-1}, v, and the value f(x_1) + v / x_1 (None if the recursion fails)."""
    v = r * f(r) + tail(r)
    xs = [r]
    for _ in range(NL - 2):
        y = f(xs[-1]) + v / xs[-1]
        if y >= 1:
            return None, v, math.inf
        xs.append(finv(y))
    return [0.0] + xs[::-1], v, f(xs[-1]) + v / xs[-1]


lo, hi = 1.0, 4.0
for _ in range(200):
    mid = (lo + hi) / 2
    if table(mid)[2] > 1:
        lo = mid
    else:
        hi = mid
R = (lo + hi) / 2
X, V, _ = table(R)
assert abs(R - 2.338371698247253) < 1e-9 and abs(V - 0.1761736401187775) < 1e-9
for i in range(1, NL):
    assert abs(X[i] * (f(X[i - 1]) - f(X[i])) - V) < 1e-9
assert abs(R * f(R) + tail(R) - V) < 1e-12
assert abs(round(X[1], 6) * round(1 - f(X[1]), 6) - 0.17617) < 5e-6
XMAX = 3.6

ALT = ("The bell curve e to the minus x squared over 2 for x from 0 to 3.6, covered by a stack of eight "
       "horizontal strips of equal area that look like a stepped temple. Each strip ends a little right of the "
       "curve. The part of each strip left of the strip above it is light. The bottom strip is a rectangle up to "
       "x = 2.34 with a dark tail under the curve beyond it.")


@figure("c13-rvgn-ziggurat", size=(4.25, 2.8), aspect="auto", alt=ALT)
def draw(c):
    r, fr = X[-1], f(X[-1])
    c.region([(0, 0), (r, 0), (r, fr), (0, fr)], color="accent", k=0.75)
    tx = [r + (XMAX - r) * i / 60 for i in range(61)]
    c.region([(r, 0)] + [(x, f(x)) for x in tx] + [(XMAX, 0)], color="accent", k=0.35)
    for i in range(1, NL):
        y0, y1 = f(X[i]), f(X[i - 1])
        if i > 1:
            c.region([(0, y0), (X[i - 1], y0), (X[i - 1], y1), (0, y1)], color="accent", k=0.75)
        c.polygon([(0, y0), (X[i], y0), (X[i], y1), (0, y1)], color="ink", width=style.CTRL)
    c.polygon([(0, 0), (r, 0), (r, fr), (0, fr)], color="ink", width=style.CTRL)
    c.axes(0, XMAX, 0, 1.0, xlabel="x", ylabel="", xticks=[0, 1, 3], yticks=[0.5, 1], over=0.12)
    c.function(f, 0, XMAX, color="accent", width=style.CURVE)
    c.label((r, 0), "r", pos="below", size="footnotesize")
    c.label((X[1], f(X[1])), "x_1", pos="above right", size="footnotesize")
