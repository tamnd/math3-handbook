"""P2, Chapter 4, fig:mle-cauchy (07-mle-computing.md). A Cauchy location log-likelihood with three local maxima.

The data are six values in three pairs: -5.1, -4.3, 0.2, 0.9, 6.4, 7.0. l(t) = -sum log(1 + (x_i - t)^2). The program
finds the local maxima on a grid of step 0.001 and asserts that there are three, near -4.21, 0.509 and 6.343, and that
the middle one is the global maximum.
"""

import math

from mhb.figlib import FULL, figure, style

DATA = [-5.1, -4.3, 0.2, 0.9, 6.4, 7.0]


def ll(t):
    return -sum(math.log(1 + (x - t) ** 2) for x in DATA)


G = [-9 + i / 1000 for i in range(19001)]
V = [ll(t) for t in G]
MAXIMA = [(G[i], V[i]) for i in range(1, len(G) - 1) if V[i] > V[i - 1] and V[i] > V[i + 1]]
assert len(MAXIMA) == 3
for (t, _), want in zip(MAXIMA, (-4.21, 0.509, 6.343)):
    assert abs(t - want) < 2e-3
assert max(MAXIMA, key=lambda m: m[1])[0] == MAXIMA[1][0]

ALT = ("The Cauchy log-likelihood of the location t from minus 9 to 10 for six values in three pairs. The curve has "
       "three humps, one over each pair. The middle hump, at t about 0.5, is the highest; the humps at minus 4.2 and "
       "6.3 are local maxima only. The data are ticks on the axis.")


@figure("p2-mle-cauchy", size=(FULL, 1.9), aspect="auto", alt=ALT)
def cauchy(a):
    a.axes(-9, 10, -32, -12, xlabel="t", ylabel=r"\ell(t)", xticks=[-8, -4, 0, 4, 8], yticks=[-30, -25, -20, -15],
           origin=(-9, -32), over=0.4, zero="")
    a.function(ll, -9, 10, n=600, color="accent", width=style.CURVE)
    for t, v in MAXIMA:
        a.point((t, v), color="accent")
        a.label((t, v), fr"{t:.2f}", pos="above", size="scriptsize")
    for x in DATA:
        a.point((x, -32), color="ink", r=1.3)
