"""P2, Chapter 9, fig:boot-consistency (05-boot-consistency.md). Bootstrap and true laws of sqrt(n)(mean - mu).

For each n in 10, 50, 250 one sample is drawn from the exponential law with mean 1 (numpy generator, seed 300 + n). The
step curve is the bootstrap distribution function of sqrt(n)(xbar* - xbar), from B = 4000 resamples. The smooth curve
is the true distribution function of sqrt(n)(Xbar - 1): Xbar is Gamma(n, n), so the value at z is P(G <= n + z sqrt(n))
with G ~ Gamma(n, 1), computed by the series e^-g sum g^k/k! in logarithms. The program checks the gamma function
against the normal limit at n = 250 and that the largest distance between the two curves falls with n (about
0.065, 0.038 and 0.010).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style

NS, B = (10, 50, 250), 4000


def gamma_cdf(g, n):
    if g <= 0:
        return 0.0
    tail = sum(math.exp(-g + k * math.log(g) - math.lgamma(k + 1)) for k in range(n))
    return 1 - tail


def true_cdf(z, n):
    return gamma_cdf(n + z * math.sqrt(n), n)


assert abs(true_cdf(0, 250) - 0.5) < 0.02 and abs(true_cdf(1, 250) - 0.8413) < 0.02
ZS = np.linspace(-3, 3, 241)
BOOT, DIST = {}, []
for n in NS:
    rng = np.random.default_rng(300 + n)
    x = rng.exponential(1.0, n)
    z = np.sort(math.sqrt(n) * (x[rng.integers(0, n, (B, n))].mean(axis=1) - x.mean()))
    BOOT[n] = z
    F = np.searchsorted(z, ZS, side="right") / B
    DIST.append(max(abs(F[i] - true_cdf(v, n)) for i, v in enumerate(ZS)))
assert DIST[0] > DIST[1] > DIST[2]

ALT = ("Three panels for n equal to 10, 50 and 250. Each shows a smooth distribution function, the true law of the "
       "scaled mean error, and a step curve, the bootstrap law from one sample. At n equal to 10 the two curves are "
       "visibly apart; at 50 they are closer, and at 250 they nearly coincide.")


@figure("p2-boot-consistency", size=(FULL, 1.9), panels=3, aspect="auto", alt=ALT)
def consistency(*axs):
    for a, n in zip(axs, NS):
        a.axes(-3, 3, 0, 1.05, xlabel="z", ylabel="", xticks=[-2, 0, 2], yticks=[0.5, 1], origin=(-3, 0), zero="")
        a.function(lambda v, n=n: true_cdf(v, n), -3, 3, color="ink", width=style.CURVE)
        z = BOOT[n]
        pts = [(-3, float(np.searchsorted(z, -3, side="right") / B))]
        for k in range(0, B, 20):
            if -3 < z[k] < 3:
                pts.append((float(z[k]), (k + 1) / B))
        pts.append((3, float(np.searchsorted(z, 3, side="right") / B)))
        a.curve(pts, color="accent", width=style.VECTOR)
        a.label((-2.8, 0.95), rf"n = {n}", pos="right", size="scriptsize")
