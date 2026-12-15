"""P1, Chapter 5, fig:dl-poisson-shapes. The Poisson law for lambda = 1, 4 and 10.

Bars of P(X = k) = e^{-lambda} lambda^k / k! for k = 0, ..., 20, with a dashed line at the mean. The program checks that the
two modes are lambda - 1 and lambda, and that the ratio P(X = k) / P(X = k - 1) is lambda / k.
"""

import math

from mhb.figlib import FULL, figure, style, tint


def poisson(lam, k):
    return math.exp(-lam) * lam ** k / math.factorial(k)


M = 20
LAWS = {lam: [poisson(lam, k) for k in range(M + 1)] for lam in (1, 4, 10)}
for lam, law in LAWS.items():
    top = max(law)
    assert abs(law[lam - 1] - top) < 1e-12 and abs(law[lam] - top) < 1e-12
    assert all(abs(law[k] / law[k - 1] - lam / k) < 1e-12 for k in range(1, M + 1))

ALT = ("Three bar charts over 0 to 20. For lambda = 1 two equal bars of height 0.37 at 0 and 1, then quickly "
       "smaller bars. For lambda = 4 two equal bars near 0.2 at 3 and 4. For lambda = 10 a low, nearly symmetric "
       "hump with two equal bars at 9 and 10. A dashed vertical line marks the mean.")

H = 4.0


@figure("p1-poisson-shapes", size=(FULL, 1.8), panels=3, share=True, aspect="auto", alt=ALT)
def shapes(a, b, c):
    for pan, lam in zip((a, b, c), (1, 4, 10)):
        for k, q in enumerate(LAWS[lam]):
            h = q * H
            pan.polygon([(k - 0.38, 0), (k + 0.38, 0), (k + 0.38, h), (k - 0.38, h)], fill=tint("accent", 0.55),
                        color="ink", width=style.GRID)
        pan.axes(-0.6, M + 0.6, 0, 0.4 * H, xlabel="k", ylabel="", xticks=[0, 5, 10, 15, 20],
                 yticks=[0.2 * H], yticklabels=["0.2"], origin=(-0.6, 0), zero="")
        pan.segment((lam, 0), (lam, 0.4 * H), color="muted", width=style.VECTOR, dash="dashed")
        pan.caption = rf"$\lambda = {lam}$"
