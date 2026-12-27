"""P7, Chapter 10, fig:cgla-first-lemma. P_n = N(0, 1), and Q_n has the density of half N(1, 1) and half N(n, 1). Panel (b) has the
Q_n-chance that the likelihood ratio is at most K, against ln K, for n = 3 and n = 5, and its limit E[V; V <= K].
"""

from math import exp, log
from statistics import NormalDist

from mhb.figlib import FULL, figure

P = NormalDist()


def ln_ratio(x, n):
    return log(0.5 * exp(x - 0.5) + 0.5 * exp(n * x - n * n / 2))


def chance(x, n):
    """The Q_n-chance of (-infinity, x]; the ratio grows with x."""
    return 0.5 * P.cdf(x - 1) + 0.5 * P.cdf(x - n)


def limit(u):
    """E[V; ln V <= u] for V = exp(X - 1/2)/2 with X normal."""
    return 0.5 * P.cdf(u + log(2) - 0.5)


STEP = 0.001
total = sum(0.5 * exp(x - 0.5) * P.pdf(x) for x in (-8 + STEP * i for i in range(10001))) * STEP    # up to x = 2
assert abs(total - limit(log(0.5) + 1.5)) < 1e-3
assert abs(chance(3, 5) - limit(ln_ratio(3, 5))) < 0.02 and limit(50) == 0.5

ALT = ("(a) A bell curve with the center 0, and a dashed curve with two lower bells of the same size, with the centers 1 and 5. "
       "(b) Three rising curves. The solid one stays below the height 0.5. The dotted one leaves it early and the dashed one later; "
       "both go up to 1.")


@figure("p7-cgla-first-lemma", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def first_lemma(a, b):
    xs = [-3 + 0.05 * i for i in range(221)]
    a.axes(-3, 8, 0, 0.42, xlabel="x", ylabel="", xticks=[-2, 0, 1, 5], yticks=(), over=0.03, zero="")
    a.curve([(x, P.pdf(x)) for x in xs if x <= 4])
    a.curve([(x, 0.5 * P.pdf(x - 1) + 0.5 * P.pdf(x - 5)) for x in xs], color="ink", dash="dashed")
    b.axes(-4, 18, 0, 1.03, xlabel="\\ln K", ylabel="", xticks=[4, 8, 12, 16], yticks=[0.5, 1], over=0.08, zero="0")
    b.construction((0, 0.5), (18, 0.5))
    b.curve([(u, limit(u)) for u in (-4 + 0.1 * i for i in range(221))])
    for n, dash in ((3, "dotted"), (5, "dashed")):
        pts = [(ln_ratio(x, n), chance(x, n)) for x in (-5 + 0.03 * i for i in range(500))]
        b.curve([p for p in pts if -4 <= p[0] <= 18], color="ink", dash=dash)
