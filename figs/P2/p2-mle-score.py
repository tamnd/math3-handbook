"""P2, Chapter 4, fig:mle-score (03-mle-information.md). Score curves of five Poisson samples.

Five samples of size n = 20 are drawn from Poisson(3) with Python's random.Random(3) by the product of uniforms method.
The score of a sample is S(lambda) = T/lambda - n with T the sum. Each curve falls and crosses 0 at its mean T/n. The
program asserts the five means (3.35, 2.6, 3.25, 2.8, 3.3), the crossing points, and that the curves are decreasing.
"""

import math
import random

from mhb.figlib import FULL, figure, style

N, LAM = 20, 3.0


def poisson(r, lam):
    lim, k, p = math.exp(-lam), 0, 1.0
    while True:
        p *= r.random()
        if p < lim:
            return k
        k += 1


rng = random.Random(3)
TOTALS = [sum(poisson(rng, LAM) for _ in range(N)) for _ in range(5)]
assert [t / N for t in TOTALS] == [3.35, 2.6, 3.25, 2.8, 3.3]


def score(t):
    return lambda lam: t / lam - N


for t in TOTALS:
    assert abs(score(t)(t / N)) < 1e-12
    assert score(t)(2) > score(t)(3) > score(t)(4.5)

ALT = ("Five falling curves of the score against lambda from 2 to 4.5, one for each of five samples of size 20 from "
       "the Poisson law with mean 3. Each curve crosses the horizontal axis at the mean of its sample, between 2.6 "
       "and 3.35, close to the true value 3, which a dashed vertical line marks.")


@figure("p2-mle-score", size=(FULL, 2.0), aspect="auto", alt=ALT)
def score_fig(a):
    a.axes(2, 4.5, -7, 14, xlabel=r"\lambda", ylabel=r"S(\lambda)", xticks=[2.5, 3, 3.5, 4],
           yticks=[-5, 0, 5, 10], origin=(2, 0), over=0.08, zero="", halo=True)
    a.segment((3, -7), (3, 14), color="ink", width=style.CTRL, dash="dashed")
    a.label((3, 14), r"\lambda = 3", pos="above", size="scriptsize")
    for t in TOTALS:
        a.function(score(t), 2, 4.5, color="accent", width=style.VECTOR)
        a.point((t / N, 0), color="accent", r=1.5)
