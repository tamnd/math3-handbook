"""N8, Chapter 6, fig:plch-hilbert. The Hilbert transform of the box on [-1, 1].

H 1_[-1,1](x) = (1/pi) ln|(x + 1)/(x - 1)|, by eq:plch-hilbert-box. The program checks the formula against the
principal value (1/pi) int_{x-1}^{x+1} dy/y at points away from 0 and +-1, that the function is odd, that it takes
the value ln 3/pi = 0.3497 at 2 and 1/2, that x times it tends to 2/pi, and that the integral of its square is 2.
"""

import math

from mhb.figlib import FULL, figure

PI = math.pi


def H(x):
    return math.log(abs((x + 1) / (x - 1))) / PI


def simpson(f, a, b, m):
    h = (b - a) / m
    return (f(a) + f(b) + sum((4 if j % 2 else 2) * f(a + j * h) for j in range(1, m))) * h / 3


for x in (2.5, -3.0, 1.7):
    assert abs(simpson(lambda y: 1 / y, x - 1, x + 1, 2000) / PI - H(x)) < 1e-9
assert all(abs(H(-x) + H(x)) < 1e-15 for x in (0.3, 2.0, 5.0))
assert round(H(2), 4) == round(H(0.5), 4) == round(math.log(3) / PI, 4) == 0.3497
assert abs(1e4 * H(1e4) - 2 / PI) < 1e-6


# int_0^oo H^2 = (1/pi^2) int_0^oo L(u)^2 (1 + 1/u^2) e^{-s} ds with u = 1 - e^{-s}, L = ln(2 e^s - 1).
def g(s):
    if s < 1e-6:
        return 4 * math.exp(-s)
    u = -math.expm1(-s)
    lv = math.log(2 * math.exp(s) - 1)
    return lv * lv * (1 + 1 / (u * u)) * math.exp(-s)


assert abs(2 * simpson(g, 0, 60, 120000) / PI ** 2 - 2) < 1e-6

ALT = ("On the interval from -4 to 4, the box equal to 1 on [-1, 1] (dashed) and its Hilbert transform, an odd "
       "curve that is 0 at 0, rises to a logarithmic peak at 1 and falls to minus infinity at -1, with the value "
       "0.3497 marked at 1/2 and at 2, and tails that decay like 2/(pi x).")


@figure("n8-plch-hilbert", size=(FULL * 0.85, 2.3), aspect="auto", alt=ALT)
def hilbert(c):
    c.axes(-4, 4, -1.5, 1.5, xlabel="x", ylabel="", xticks=[-3, -2, -1, 1, 2, 3], yticks=[-1, 1], over=0.25, origin=(-4, 0))
    c.path([(-4, 0), (-1, 0), (-1, 1), (1, 1), (1, 0), (4, 0)], color="muted", width=0.7, dash="dashed")
    c.function(H, -4, 4, n=1601, ymax=1.5, color="accent", width=1.0)
    for x in (0.5, 2.0):
        c.point((x, H(x)), color="accent", r=1.5)
    c.label((2.0, H(2.0)), "0.3497", pos="above right", size="scriptsize", gap=3)
    c.label((-2.6, H(-2.6)), r"H\mathbf{1}_{[-1,1]}", pos="below", size="scriptsize", color="accent", gap=5)
