"""G26, Chapter 9, fig:jhne-transport. The increasing map T of step 1 for f(t) = e^{-t} on (0, infinity).

F(t) = 1 - e^{-t} is the area under f to the left of t, and G(s) = Phi(s sqrt(2 pi)) is the area under the Gaussian
density e^{-pi s^2} to the left of s. The map is T = G^{-1} o F. The program computes T by bisection with math.erf and
checks the values T(0.5) = -0.1078 and T(1.5) = 0.3038 and the equal areas.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def F(t):
    return 1 - math.exp(-t)


def G(s):
    return 0.5 * (1 + math.erf(s * math.sqrt(math.pi)))


def T(t):
    lo, hi, y = -5.0, 5.0, F(t)
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if G(mid) < y else (lo, mid)
    return (lo + hi) / 2


T1, T2 = T(0.5), T(1.5)
assert np.allclose([T1, T2], [-0.1078, 0.3038], atol=1e-4)
# the areas by the trapezoid rule
for t, s in ((0.5, T1), (1.5, T2)):
    a = np.linspace(0, t, 4001)
    b = np.linspace(-6, s, 40001)
    assert np.allclose(np.trapezoid(np.exp(-a), a), np.trapezoid(np.exp(-math.pi * b**2), b), atol=1e-6)


def under(f, x0, x1, n=120):
    xs = np.linspace(x0, x1, n)
    return [(x0, 0.0)] + [(x, f(x)) for x in xs] + [(x1, 0.0)]


def ftop(t):
    return math.exp(-t)


def gbot(s):
    return math.exp(-math.pi * s * s)


ALT = ("Two graphs, one above the other. Top: the decreasing curve e to the minus t for t from 0 to 4, with the "
       "area from 0 to 0.5 shaded dark and the area from 0.5 to 1.5 shaded light. Bottom: the bell curve e to the "
       "minus pi s squared, with the area to the left of T(0.5) shaded dark and the area from T(0.5) to T(1.5) "
       "shaded light. The dark areas are equal, and so are the light areas.")


@figure("g26-jhne-transport", size=(FULL, 3.6), panels=2, cols=1, alt=ALT)
def transport(top, bot):
    top.view(-0.4, 4.4, -0.3, 1.25)
    top.region(under(ftop, 0.5, 1.5), color="accent", k=0.7)
    top.region(under(ftop, 0.0, 0.5), color="accent", k=0.35)
    top.axes(0, 4.2, 0, 1.15, xlabel="t", ylabel="", xticks=[0.5, 1.5, 3], yticks=[1])
    top.function(ftop, 0, 4.0, color="accent")
    top.label((2.6, 0.32), "f(t) = e^{-t}", pos="center")
    bot.view(-2.0, 2.0, -0.3, 1.25)
    bot.region(under(gbot, T1, T2), color="accent", k=0.7)
    bot.region(under(gbot, -1.8, T1), color="accent", k=0.35)
    bot.axes(-1.8, 1.8, 0, 1.15, xlabel="s", ylabel="", xticks=[-1, 1], yticks=[])
    bot.function(gbot, -1.8, 1.8, color="accent")
    bot.point((T1, 0), "T(0.5)", pos="below left")
    bot.point((T2, 0), "T(1.5)", pos="below right")
    bot.label((1.15, 0.55), "e^{-\\pi s^2}", pos="center")
