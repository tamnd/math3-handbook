"""P2, Chapter 4, fig:mle-likelihood-n (01-mle-likelihood.md). Scaled binomial likelihoods for n = 10, 40, 160.

Each curve is L(p)/L(0.3) for x = 0.3 n successes in n trials, so each peaks at 1 at p = 0.3. The program asserts the
peak, and that the width of the set {L/L_max >= 0.15} shrinks by about a half when n grows four times; for large n
the width is about 2 * 1.95 * sqrt(0.21/n), from the normal shape of the likelihood.
"""

import math

from mhb.figlib import FULL, figure, style

P0 = 0.3
NS = (10, 40, 160)


def rel(n):
    x = round(P0 * n)

    def f(p):
        if p <= 0 or p >= 1:
            return 0.0
        return math.exp(x * math.log(p / P0) + (n - x) * math.log((1 - p) / (1 - P0)))
    return f


def width(f):
    g = [i / 20000 for i in range(1, 20000)]
    inside = [p for p in g if f(p) >= 0.15]
    return inside[-1] - inside[0]


W = [width(rel(n)) for n in NS]
for w0, w1 in zip(W, W[1:]):
    assert 0.42 < w1 / w0 < 0.56
for n, w in zip(NS, W):
    assert abs(rel(n)(P0) - 1) < 1e-12
    assert abs(w - 2 * 1.948 * math.sqrt(P0 * (1 - P0) / n)) < 0.05

ALT = ("Three humps over p from 0 to 1, all with the peak 1 at p equal to 0.3. The hump for n equal to 10 is wide, the "
       "one for n equal to 40 is half as wide, and the one for n equal to 160 is narrow.")


@figure("p2-mle-likelihood-n", size=(FULL, 1.9), aspect="auto", alt=ALT)
def likelihood_n(a):
    a.axes(0, 1, 0, 1.1, xlabel="p", ylabel=r"L(p)/L(\hat p)", xticks=[0, 0.3, 0.5, 1],
           yticks=[0.5, 1], over=0.03, zero="0", halo=True)
    styles = [("series3", "dotted"), ("series2", "dashed"), ("series1", "solid")]
    for (col, dash), n in zip(styles, NS):
        a.function(rel(n), 0.001, 0.999, n=400, color=col, width=style.CURVE, dash=dash)
    a.label((0.58, rel(10)(0.58)), "n = 10", pos="right", color="series3", size="scriptsize", halo=True)
    a.label((0.43, rel(40)(0.43)), "n = 40", pos="right", color="series2", size="scriptsize", halo=True)
    a.segment((0.33, 0.8), (0.6, 0.9), color="muted", width=style.CONSTR)
    a.label((0.6, 0.9), "n = 160", pos="right", color="series1", size="scriptsize", halo=True)
