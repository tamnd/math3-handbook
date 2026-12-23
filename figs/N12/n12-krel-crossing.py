"""N12, Chapter 7, fig:krel-crossing. A crossing and an avoided crossing of two eigenvalues.

T(beta) = [[beta, gamma], [gamma, -beta]] has the eigenvalues +-sqrt(beta^2 + gamma^2). (a) gamma = 0: the lines
+-beta cross at 0. (b) gamma = 0.3: the two curves keep the gap 2 gamma = 0.6 at beta = 0, with the lines of (a)
dashed. The program checks the formula against numpy on a grid, and that the Taylor partial sums of
sqrt(beta^2 + gamma^2) at 0 converge for beta = 0.25 < gamma and diverge for beta = 0.35 > gamma.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

G = 0.3
for g in (0.0, G):
    for b in np.linspace(-1, 1, 41):
        ev = np.linalg.eigvalsh(np.array([[b, g], [g, -b]]))
        assert np.allclose(ev, [-math.hypot(b, g), math.hypot(b, g)], atol=1e-14)


def partial(b, n):
    # sqrt(g^2 + b^2) = g sum_k binom(1/2, k) (b/g)^(2k)
    s, c = 0.0, 1.0
    for k in range(n + 1):
        s += c * (b / G) ** (2 * k)
        c *= (0.5 - k) / (k + 1)
    return G * s


assert abs(partial(0.25, 200) - math.hypot(0.25, G)) < 1e-12
assert abs(partial(0.35, 200) - math.hypot(0.35, G)) > 1

ALT = ("Two panels against beta from -1 to 1. Left: two straight lines, beta and -beta, that cross at the "
       "origin. Right: two curves, the upper one above 0.3 and the lower one below -0.3, closest at beta = 0 with "
       "the gap 0.6 marked, and the crossing lines of the left panel dashed behind them.")


@figure("n12-krel-crossing", size=(FULL, 2.0), panels=2, aspect="auto", share=False, alt=ALT)
def crossing(a, b):
    for c in (a, b):
        c.axes(-1, 1, -1.1, 1.1, xlabel="\\beta", ylabel="", xticks=[-1, 1], yticks=[-1, 1])
    a.function(lambda t: t, -1, 1, n=2, color="series1")
    a.function(lambda t: -t, -1, 1, n=2, color="series2")
    for s in (1, -1):
        b.function(lambda t, s=s: s * t, -1, 1, n=2, color="muted", width=0.5, dash="dashed")
    b.function(lambda t: math.hypot(t, G), -1, 1, n=200, color="series1")
    b.function(lambda t: -math.hypot(t, G), -1, 1, n=200, color="series2")
    b.segment((0, -G), (0, G), color="ink", width=0.6)
    b.label((0, 0.15), "2\\gamma", pos="right", size="scriptsize", halo=True)
    a.caption = r"$\gamma = 0$"
    b.caption = r"$\gamma = 0.3$"
