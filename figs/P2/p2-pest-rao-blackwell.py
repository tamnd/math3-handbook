"""P2, Chapter 3, fig:pest-rao-blackwell (07-pest-rao-blackwell.md). A crude estimator of e^-lambda and its improvement.

The model is a Poisson sample of size n = 10 with lambda = 1, and the target is P(X = 0) = e^-1 = 0.368. The crude
estimator 1{X_1 = 0} takes the values 0 and 1. Its Rao-Blackwell version is E(1{X_1 = 0} | T) = (1 - 1/n)^T with
T = X_1 + ... + X_n, which has the Poisson law with mean 10. The figure draws both laws as spikes. The program checks
that both means equal e^-1, and the variances e^-1 (1 - e^-1) = 0.2325 and e^-2 (e^(1/10) - 1) = 0.01423.
"""

import math

from mhb.figlib import FULL, figure, style

n, lam = 10, 1.0
target = math.exp(-lam)
CRUDE = {0.0: 1 - target, 1.0: target}
RB = {}
for t in range(80):
    p = math.exp(-n * lam + t * math.log(n * lam) - math.lgamma(t + 1))
    x = (1 - 1 / n) ** t
    RB[x] = RB.get(x, 0) + p


def mv(law):
    m = sum(x * p for x, p in law.items())
    return m, sum((x - m) ** 2 * p for x, p in law.items())


mc, vc = mv(CRUDE)
mr, vr = mv(RB)
assert abs(mc - target) < 1e-12 and abs(mr - target) < 1e-12
assert abs(vc - 0.2325) < 1e-4 and abs(vr - math.exp(-2 * lam) * (math.exp(lam / n) - 1)) < 1e-12
assert abs(vr - 0.01423) < 1e-5

ALT = ("Spikes on an axis from 0 to 1. Two grey spikes stand at 0 and 1, with heights 0.63 and 0.37: the law of the "
       "crude estimator. Many thin coloured spikes cluster between 0.1 and 0.8, with the tallest near 0.35 to 0.4: the "
       "law of the improved estimator. A dashed line marks the target e to the minus 1, about 0.37.")


@figure("p2-pest-rao-blackwell", size=(FULL, 2.0), aspect="auto", alt=ALT)
def rao_blackwell(a):
    a.axes(0, 1.05, 0, 0.7, xlabel=r"\text{estimate}", ylabel=r"\text{probability}", xticks=[0, 0.25, 0.5, 0.75, 1],
           yticks=[0.2, 0.4, 0.6], over=0.04, zero="")
    for x, p in CRUDE.items():
        a.segment((x, 0), (x, p), color="muted", width=2.2)
    for x, p in RB.items():
        if p > 1e-4:
            a.segment((x, 0), (x, p), color="accent", width=style.VECTOR)
    a.segment((target, 0), (target, 0.66), color="ink", width=style.CTRL, dash="dashed")
    a.label((target, 0.66), r"e^{-1}", pos="above", size="scriptsize")
    a.label((1, target), r"\mathbf{1}\{X_1 = 0\}", pos="left", color="muted", size="scriptsize")
    a.label((0.6, 0.12), r"(1 - 1/n)^T", pos="above right", color="accent", size="scriptsize")
