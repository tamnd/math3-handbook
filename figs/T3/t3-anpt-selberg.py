from math import log, log10

import numpy as np
from _anpt import primes
from mhb.figlib import FULL, figure

N, SMALL = 10 ** 6, 60
P = np.array(primes(N))
L = np.log(P)
W1, W2 = np.zeros(N + 1), np.zeros(N + 1)         # the weights of the primes and of the products of two primes
W1[P] = L ** 2
for p, l in zip(P, L):
    q = P[: np.searchsorted(P, N // p, side="right")]
    if len(q) == 0:
        break
    W2[p * q] += l * L[: len(q)]                  # every ordered pair (p, q) counts
S1, S2 = np.cumsum(W1), np.cumsum(W2)
rest = {x: (S1[x] + S2[x]) / x - 2 * log(x) for x in (100, 1000, 10 ** 4, 10 ** 5, N)}
for x, r in zip(rest, (-4.34660, -4.57613, -4.64294, -4.65909, -4.66580)):
    assert abs(rest[x] - r) < 1e-5
assert abs(W2[6] - 2 * log(2) * log(3)) < 1e-12 and abs(W2[4] - log(2) ** 2) < 1e-12
XS = [int(round(10 ** (1 + 5 * k / 200))) for k in range(201)]
ALT = ("Left: bars at the primes and at the products of two primes up to 60. Solid bars at the primes grow from 0.5 to 17, and thin dashed bars at the "
       "products stay below 8. Right: against x on a logarithmic axis up to one million, the sum "
       "of all weights up to x divided by x is a curve that runs parallel to the dashed line 2 log x, at a distance "
       "near 4.7. Two lower curves are the parts of the primes and of the products.")


@figure("t3-anpt-selberg", size=(FULL, 2.6), aspect="auto", panels=2, share=False, ratios=(1.2, 1), alt=ALT)
def selberg(c, d):
    c.axes(0, SMALL, 0, 18, xlabel="n", ylabel="", xticks=[10, 20, 30, 40, 50, 60], yticks=[5, 10, 15], over=2.5, zero="")
    for n in range(2, SMALL + 1):
        if W1[n]:
            c.segment((n, 0), (n, W1[n]), color="accent", width=1.6)
        elif W2[n]:
            c.segment((n, 0), (n, W2[n]), color="ink", width=0.8, dash="dashed")
            c.point((n, W2[n]), r=1.1)
    d.axes(1, 6, 0, 28, xlabel="x", ylabel="", xticks=range(1, 7), origin=(1, 0), over=0.25, zero="", yticks=[10, 20],
           xticklabels=["10", "", "10^3", "", "10^5", ""])
    d.segment((1, 2 * log(10)), (6, 2 * log(N)), color="ink", dash="dashed", width=0.8)
    d.curve([(log10(x), (S1[x] + S2[x]) / x) for x in XS], width=1.2)
    d.curve([(log10(x), S1[x] / x) for x in XS], color="ink", width=0.6)
    d.curve([(log10(x), S2[x] / x) for x in XS], color="ink", dash="dotted", width=0.9)
    d.label((4.4, 2 * log(10 ** 4.4)), r"2 \log x", pos="above left", size="footnotesize")
    c.caption = "weights"
    d.caption = "sums, divided by x"
