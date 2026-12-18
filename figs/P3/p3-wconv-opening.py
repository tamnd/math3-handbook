"""P3, Chapter 5, fig:wconv-opening. Histograms of standardized binomial counts against the normal density.

For S binomial with p = 0.3 and n = 5, 20, 100, the law of (S - np) / sqrt(np(1-p)) has atoms h apart, with
h = 1 / sqrt(np(1-p)). Each atom of mass q is drawn as a bar of width h and height q / h, so that the bars have the
total area 1. The dashed curve is the standard normal density. The program checks that the masses add up to 1 and
that the largest gap between the bar heights at the atoms and the normal density falls as n grows.
"""

import math

from mhb.figlib import FULL, figure

P = 0.3
NS = (5, 20, 100)


def law(n):
    mu, sd = n * P, math.sqrt(n * P * (1 - P))
    out = []
    for k in range(n + 1):
        lg = math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1)
        out.append(((k - mu) / sd, math.exp(lg + k * math.log(P) + (n - k) * math.log(1 - P))))
    return out, 1 / sd


def phi(x):
    return math.exp(-x * x / 2) / math.sqrt(2 * math.pi)


GAPS = []
for n in NS:
    atoms, h = law(n)
    assert abs(sum(q for _, q in atoms) - 1) < 1e-12
    GAPS.append(max(abs(q / h - phi(x)) for x, q in atoms))
assert GAPS[0] > GAPS[1] > GAPS[2]

ALT = ("Three histograms over -3.5 to 3.5 with a dashed bell curve. For n = 5 there are five wide bars that are "
       "skewed and fit the curve badly. For n = 20 the bars are narrower and closer. For n = 100 the narrow bars "
       "almost follow the curve.")


@figure("p3-wconv-opening", size=(FULL, 1.9), panels=3, share=False, aspect="auto", alt=ALT)
def opening(*cs):
    for cv, n in zip(cs, NS):
        atoms, h = law(n)
        cv.axes(-3.5, 3.5, 0, 0.5, xlabel="x", ylabel="", xticks=[-3, 0, 3], yticks=[0.2, 0.4],
                origin=(-3.5, 0), over=0.45)
        for x, q in atoms:
            if -3.5 <= x - h / 2 and x + h / 2 <= 3.5:
                box = [(x - h / 2, 0), (x - h / 2, q / h), (x + h / 2, q / h), (x + h / 2, 0)]
                cv.region(box, color="accent")
                cv.path(box, color="accent", width=0.5)
        cv.function(phi, -3.5, 3.5, color="ink", width=0.7, dash="dashed")
        cv.caption = rf"$n = {n}$"
