"""P7, Chapter 11, fig:brvm-one-likelihood. (a) The logarithm of the likelihood of 6 heads in 20 tosses minus its largest value, and
the parabola with the same second derivative at 0.3. (b) The likelihood and the density of Beta(20, 5), each divided by its
largest value.
"""

import math

from mhb.figlib import FULL, figure

N, K, P = 20, 6, 0.3
LOW = -8.0


def loglik(t):
    return K * math.log(t / P) + (N - K) * math.log((1 - t) / (1 - P))


def parabola(t):
    return -N * (t - P) ** 2 / (2 * P * (1 - P))


def prior(t):
    top = 19 / 23
    return math.exp(19 * math.log(t / top) + 4 * math.log((1 - t) / (1 - top)))


H = 1e-4
assert abs((loglik(P + H) - 2 * loglik(P) + loglik(P - H)) / H ** 2 + N / (P * (1 - P))) < 0.01
TS = [0.002 * i for i in range(1, 500)]
assert abs(max(TS, key=loglik) - P) < 1e-9 and abs(max(TS, key=prior) - 19 / 23) < 2e-3

ALT = ("(a) A solid curve and a dashed parabola with the same top 0 at 0.3. They agree near the top. On the left the solid curve falls faster, "
       "on the right it lies a little above the parabola. (b) A solid bell curve with its top at 0.3 and a dotted one with its top at 0.83, both of the "
       "height 1.")


@figure("p7-brvm-one-likelihood", size=(FULL, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def one_likelihood(a, b):
    a.axes(0, 1, LOW, 0.5, xlabel="\\theta", ylabel="", xticks=[0.3, 0.5, 1], yticks=[-8, -4, 0], over=0.07, zero="", origin=(0, LOW))
    a.curve([(t, loglik(t)) for t in TS if loglik(t) >= LOW])
    a.curve([(t, parabola(t)) for t in TS if parabola(t) >= LOW], color="ink", dash="dashed", width=0.9)
    a.caption = "the logarithm of the likelihood"
    b.axes(0, 1, 0, 1.03, xlabel="\\theta", ylabel="", xticks=[0.3, 0.83, 1], yticks=[0.5, 1], over=0.07, zero="0")
    b.curve([(t, math.exp(loglik(t))) for t in TS])
    b.curve([(t, prior(t)) for t in TS], color="ink", dash="dotted", width=1.1)
    b.caption = "the likelihood and the prior density"
