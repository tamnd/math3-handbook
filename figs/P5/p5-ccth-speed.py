"""P5, Chapter 9, fig:ccth-speed. Proved rates for the noise 0.11 and the error 0.001, and the approximation.

For each length the program finds by halving the largest log(M - 1) for which the sum of the dependence testing bound is
at most 0.001. It checks the rates of the table in the chapter. The horizontal axis is logarithmic, from 100 to 100,000.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

P, DELTA, NORMAL = 0.11, 0.001, 3.0902323
C = 1 + P * math.log2(P) + (1 - P) * math.log2(1 - P)
V = P * (1 - P) * math.log2((1 - P) / P)**2
assert abs(math.erfc(NORMAL / math.sqrt(2)) / 2 - DELTA) < 1e-9 and abs(V - 0.891) < 5e-4


def rate(n):
    t = np.arange(n + 1)
    fact = np.concatenate([[0], np.cumsum(np.log2(np.arange(1, n + 1)))])
    choose = fact[n] - fact - fact[::-1]
    right = t * math.log2(P) + (n - t) * math.log2(1 - P)
    low, high = 0.0, float(n)
    for _ in range(50):
        mid = (low + high) / 2
        if np.exp2(choose + np.minimum(right, mid - n - 1)).sum() <= DELTA:
            low = mid
        else:
            high = mid
    return low / n


def curve(n):
    return C - math.sqrt(V / n) * NORMAL


LENGTHS = (100, 200, 500, 1000, 2000, 5000, 10000, 20000, 50000, 100000)
RATE = {n: rate(n) for n in LENGTHS}
assert np.allclose([rate(128), RATE[200], RATE[500], RATE[1000], RATE[2000], RATE[10000]],
                   [0.214, 0.275, 0.362, 0.404, 0.433, 0.471], atol=6e-4)
assert np.allclose([curve(128), curve(1000)], [0.242, 0.408], atol=6e-4)
assert all(RATE[n] < curve(n) for n in LENGTHS)


def across(n):
    return (math.log10(n) - 2) / 3


ALT = ("A graph with the length n from 100 to 100,000 on a logarithmic horizontal axis and the rate from 0 to 0.5 on the "
       "vertical axis. Ten points rise from LOW at 100 to HIGH at 100,000. A curve runs a little above the points and "
       "comes closer to them. A dashed line at 0.5 marks the capacity.")
ALT = ALT.replace("LOW", f"{RATE[100]:.2f}").replace("HIGH", f"{RATE[100000]:.2f}")


@figure("p5-ccth-speed", size=(FULL, 2.4), aspect="auto", alt=ALT)
def speed(c):
    c.axes(0, 1, 0, 0.55, xlabel="n", ylabel="", xticks=[0, 1 / 3, 2 / 3, 1],
           xticklabels=["100", "1000", "10{,}000", "100{,}000"], yticks=[0.1, 0.2, 0.3, 0.4, 0.5], origin=(0, 0),
           over=0.04, zero="")
    c.segment((0, C), (1, C), color="ink", width=0.9, dash="dashed")
    c.curve([(across(n), curve(n)) for n in np.logspace(2, 5, 90)])
    for n in LENGTHS:
        c.point((across(n), RATE[n]), color="ink", r=2)
    c.label((0.12, C), "C", pos="above", size="footnotesize", gap=3)
