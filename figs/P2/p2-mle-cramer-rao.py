"""P2, Chapter 4, fig:mle-cramer-rao (04-mle-cramer-rao.md). Three unbiased estimators of a Poisson mean and the bound.

For n = 10 Poisson counts with the mean lambda, the bound is lambda/n, and the sample mean reaches it. The sample
variance S^2 is also unbiased, with the variance lambda/n + 2 lambda^2/(n - 1), and (Xbar + S^2)/2 has the variance
lambda/n + lambda^2/(2(n - 1)), since Cov(Xbar, S^2) = lambda/n. The program checks these formulas by an exact sum over
all samples of size 3 (counts up to 30) at lambda = 1.3.
"""

import itertools
import math

from mhb.figlib import FULL, figure, style

N = 10


def v_mean(lam, n=N):
    return lam / n


def v_s2(lam, n=N):
    return lam / n + 2 * lam ** 2 / (n - 1)


def v_avg(lam, n=N):
    return lam / n + lam ** 2 / (2 * (n - 1))


def exact_check(lam=1.3, n=3, top=30):
    pmf = [math.exp(-lam + k * math.log(lam) - math.lgamma(k + 1)) for k in range(top + 1)]
    m = {"s2": [0.0, 0.0], "avg": [0.0, 0.0], "mean": [0.0, 0.0]}
    for xs in itertools.product(range(top + 1), repeat=n):
        w = pmf[xs[0]] * pmf[xs[1]] * pmf[xs[2]]
        xb = sum(xs) / n
        s2 = sum((x - xb) ** 2 for x in xs) / (n - 1)
        for key, val in (("s2", s2), ("avg", (xb + s2) / 2), ("mean", xb)):
            m[key][0] += w * val
            m[key][1] += w * val * val
    for key, f in (("s2", v_s2), ("avg", v_avg), ("mean", v_mean)):
        mean, sq = m[key]
        assert abs(mean - lam) < 1e-9                       # unbiased
        assert abs(sq - mean ** 2 - f(lam, n)) < 1e-9        # the variance formula


exact_check()
for lam in (0.5, 1, 2, 3):
    assert v_mean(lam) <= v_avg(lam) <= v_s2(lam)

ALT = ("Three curves of variance against lambda from 0 to 3 for samples of 10 Poisson counts. The lowest is the "
       "straight line lambda over 10, the bound, which the sample mean reaches. Above it are the parabola of the "
       "average of the mean and the sample variance, and above that the steeper parabola of the sample variance.")


@figure("p2-mle-cramer-rao", size=(FULL, 2.0), aspect="auto", alt=ALT)
def cramer_rao(a):
    a.axes(0, 3, 0, 2.4, xlabel=r"\lambda", ylabel=r"\text{variance}", xticks=[1, 2, 3], yticks=[0.5, 1, 1.5, 2],
           over=0.08, zero="0")
    a.function(v_s2, 0, 3, color="ink", width=style.VECTOR, dash="dashed")
    a.function(v_avg, 0, 3, color="ink", width=style.VECTOR, dash="dotted")
    a.function(v_mean, 0, 3, color="accent", width=style.CURVE)
    a.label((2.9, v_s2(2.9)), r"S^2", pos="left", size="scriptsize")
    a.label((3, v_avg(3)), r"(\bar X + S^2)/2", pos="above left", size="scriptsize")
    a.label((3, v_mean(3)), r"\bar X:\ \lambda/n", pos="above left", color="accent", size="scriptsize")
