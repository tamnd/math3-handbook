"""P5, Chapter 6, fig:lziv-beta. Two densities of a coin, before and after a word with seven zeros and a one.

After b ones and a zeros the density with the parameters 1/2, 1/2 becomes the beta density with b + 1/2 and a + 1/2,
and the uniform density becomes the one with b + 1 and a + 1. The program checks the areas, the two peaks, and that the
mean of each density is the chance that the rule gives to the next one.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

A, B, TOP = 7, 1, 4.3


def beta(p, q):
    c = math.gamma(p + q) / math.gamma(p) / math.gamma(q)
    return lambda t: c * t ** (p - 1) * (1 - t) ** (q - 1)


HALF, FLAT = beta(B + 0.5, A + 0.5), beta(B + 1, A + 1)
T = np.linspace(0, 1, 201)
FINE = (np.arange(200000) + 0.5) / 200000
for f, start in ((HALF, 0.5), (FLAT, 1.0)):
    assert abs(np.mean(f(FINE)) - 1) < 1e-4
    assert abs(np.mean(FINE * f(FINE)) - (B + start) / (A + B + 2 * start)) < 1e-4
PEAKS = [float(FINE[np.argmax(f(FINE))]) for f in (HALF, FLAT)]
assert np.allclose(PEAKS, [1 / 14, 1 / 8], atol=1e-4)
assert max(HALF(PEAKS[0]), FLAT(PEAKS[1])) < TOP

END = (1 - math.sqrt(1 - 4 / (math.pi * TOP) ** 2)) / 2       # the density has the value TOP there
ARC = np.concatenate([np.geomspace(END, 0.5, 90), 1 - np.geomspace(END, 0.5, 90)[::-1]])
assert abs(beta(0.5, 0.5)(END) - TOP) < 1e-9
assert abs(beta(0.5, 0.5)(0.5) - 2 / math.pi) < 1e-12

ALT = ("Two panels over the axis from 0 to 1. Left: a solid curve in the shape of a U, with the height 0.64 in the "
       "middle and no bound at both ends, and a dashed horizontal line at the height 1. Right: two hills near the left "
       "end. The solid one has its peak 4.0 at 0.07, the dashed one has its peak 3.5 at 0.125. Both are close to 0 "
       "from 0.6 on.")


@figure("p5-lziv-beta", size=(FULL, 2.1), panels=2, aspect="auto", alt=ALT)
def densities(a, b):
    for c in (a, b):
        c.axes(0, 1, 0, TOP, xlabel=r"\theta", ylabel="", xticks=[0.5, 1], yticks=[1, 2, 3, 4], over=0.06)
    a.segment((0, 1), (1, 1), color="ink", width=0.9, dash="dashed")
    a.curve([(t, beta(0.5, 0.5)(t)) for t in ARC])
    b.curve([(t, FLAT(t)) for t in T], color="ink", width=0.9, dash="dashed")
    b.curve([(t, HALF(t)) for t in T])
    a.caption = "before the word"
    b.caption = "after the word"
