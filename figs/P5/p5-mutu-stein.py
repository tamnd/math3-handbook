"""P5, Chapter 2, fig:mutu-stein. The laws of the mean log ratio for the coins 0.5 (law p) and 0.6 (law q).

For a word with k heads in n tosses the mean log ratio is (k log(0.5/0.6) + (n - k) log(0.5/0.4))/n. Its law comes from
the binomial law of k. The program checks the two means, and that the overlap of the laws is smaller for n = 200.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

UP, DOWN = math.log2(0.5 / 0.4), math.log2(0.5 / 0.6)
WIDTH = UP - DOWN


def binomial(n, a):
    return [math.exp(math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1) + k * math.log(a)
                     + (n - k) * math.log(1 - a)) for k in range(n + 1)]


def values(n):
    return [(k * DOWN + (n - k) * UP) / n for k in range(n + 1)]


def steps(n, a):
    """The outline of the bars of the law, from left to right."""
    out = []
    for v, w in sorted(zip(values(n), binomial(n, a))):
        if w > 2e-5:
            out += [(v - WIDTH / (2 * n), w), (v + WIDTH / (2 * n), w)]
    return [(out[0][0], 0.0), *out, (out[-1][0], 0.0)]


MEAN_P, MEAN_Q = 0.5 * DOWN + 0.5 * UP, 0.6 * DOWN + 0.4 * UP
assert np.allclose([MEAN_P, MEAN_Q], [0.0294, -0.0290], atol=6e-5)
for n in (20, 200):
    assert np.isclose(np.dot(values(n), binomial(n, 0.5)), MEAN_P)
    assert np.isclose(np.dot(values(n), binomial(n, 0.6)), MEAN_Q)
OVERLAP = [sum(map(min, binomial(n, 0.5), binomial(n, 0.6))) for n in (20, 200)]
assert np.allclose(OVERLAP, [0.65, 0.16], atol=0.01)

ALT = ("Two panels, each with two laws drawn as steps in the shape of a hill. The law under q is a little to the "
       "left of 0, and the law under p is a little to the right. Dashed vertical lines mark the means -0.029 and "
       "0.029. Left: for n = 20 the axis runs from -0.3 to 0.3, and the hills lie over each other for the most part. "
       "Right: for n = 200 the axis runs only from -0.1 to 0.1, and only the sides of the hills lie over each other.")


@figure("p5-mutu-stein", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def stein(a, b):
    for c, n, x1, y1, yt in ((a, 20, 0.36, 0.215, [0.1, 0.2]), (b, 200, 0.12, 0.067, [0.03, 0.06])):
        ticks = [-0.3, 0.3] if n == 20 else [-0.1, 0.1]
        c.region(steps(n, 0.5), color="accent", k=0.75)
        c.axes(-x1, x1, 0, y1, xlabel="", ylabel="", xticks=ticks, yticks=yt, origin=(-x1, 0), over=0.04 * y1, zero="")
        c.label((0, 0), "0", pos="below", size="footnotesize", gap=2.6)
        c.tick((0, 0), (0, 1))
        c.curve(steps(n, 0.5), color="accent", width=0.9)
        c.curve(steps(n, 0.6), color="ink", width=0.8)
        c.segment((MEAN_P, 0), (MEAN_P, y1), color="accent", width=0.7, dash="dashed")
        c.segment((MEAN_Q, 0), (MEAN_Q, y1), color="ink", width=0.7, dash="dashed")
        c.label((MEAN_P + 0.03 * x1, 0.96 * y1), "p", pos="right", color="accent")
        c.label((MEAN_Q - 0.03 * x1, 0.96 * y1), "q", pos="left")
        c.caption = f"$n = {n}$"
