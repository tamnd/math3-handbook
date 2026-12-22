"""T3, Chapter 2, fig:anzf-bernoulli. The first four periodic Bernoulli functions on [-1, 2].

The program checks that the mean values over a period are 0, that the functions of index 2, 3 and 4 are continuous at
the integers, and the extreme values that stand on the vertical axes."""

import math

from mhb.figlib import FULL, figure

B = [1, -1 / 2, 1 / 6, 0, -1 / 30]


def poly(k, x):
    return sum(math.comb(k, j) * B[j] * x ** (k - j) for j in range(k + 1))


def value(k, x):
    return poly(k, x - math.floor(x))


for k in (1, 2, 3, 4):
    assert abs(sum(value(k, (i + 0.5) / 2000) for i in range(2000)) / 2000) < 1e-7
    assert k == 1 or abs(poly(k, 1) - poly(k, 0)) < 1e-12
TOP = {k: max(value(k, i / 6000) for i in range(6000)) for k in (2, 3, 4)}
LOW = {k: min(value(k, i / 6000) for i in range(6000)) for k in (2, 3, 4)}
assert abs(TOP[2] - 1 / 6) < 1e-12 and abs(LOW[2] + 1 / 12) < 1e-12
assert abs(TOP[3] - 0.0481) < 5e-5 and abs(LOW[3] + 0.0481) < 5e-5
assert abs(TOP[4] - 7 / 240) < 1e-9 and abs(LOW[4] + 1 / 30) < 1e-12

ALT = ("Four graphs with period 1 on the interval from -1 to 2. The first is a sawtooth from -1/2 to 1/2 with jumps at "
       "the integers. The second consists of parabola arcs with corners of height 1/6 at the integers. The third looks "
       "like a sine wave of height 0.048. The fourth looks like a negative cosine wave between -1/30 and 7/240.")

TICKS = {1: (0.5, r"\frac{1}{2}", -0.5, r"-\frac{1}{2}"), 2: (1 / 6, r"\frac{1}{6}", -1 / 12, r"-\frac{1}{12}"),
         3: (TOP[3], "0.048", LOW[3], "-0.048"), 4: (7 / 240, r"\frac{7}{240}", -1 / 30, r"-\frac{1}{30}")}


@figure("t3-anzf-bernoulli", size=(FULL, 2.9), panels=4, cols=2, aspect="auto", share=False, alt=ALT)
def bernoulli(*cs):
    for k, c in zip((1, 2, 3, 4), cs):
        top, name, low, name2 = TICKS[k]
        c.axes(-1, 2.15, 1.08 * low, 1.35 * top, xlabel="x", ylabel="", xticks=[-1, 1, 2], yticks=[low, top],
               yticklabels=["", ""], over=0, zero="", origin=(-1.0, 0.0), bare=("x-1", "x1", "x2"))
        c.label((-1.02, top), name, pos="left", size="footnotesize")
        c.label((-1.02, low), name2, pos="left", size="footnotesize")
        for x in (-1, 0, 1, 2):
            c.label((x, 1.1 * low), str(x), pos="below", size="footnotesize")
        for n in (-1, 0, 1):
            pts = [(n + i / 120, poly(k, i / 120)) for i in range(121)]
            c.curve(pts, color="series1", width=1.1)
            if k == 1:
                c.point((n, -0.5), color="series1", r=1.4)
                c.point((n + 1, 0.5), color="series1", hollow=True, r=1.4)
        c.label((0.5, 1.6 * top), rf"\tilde B_{k}(x)", pos="center", size="small")
