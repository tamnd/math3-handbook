"""P8, Chapter 9, fig:vcu-opening. The empirical distribution function of a sample, and the largest error over half-lines.

The uniform law on [0, 1]. Panel (a) takes 20 points with a fixed seed and finds the largest value of |F_N(t) - t|,
which is reached at a sample point, from the left or from the right. Panel (b) takes the first N points of one sample of
100,000 points for 21 values of N. The program checks that the error times sqrt(N) stays between 0.4 and 1.5.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def error(x):
    """The largest error over half-lines, with the place and the value of F_N that gives it."""
    x, n = np.sort(x), len(x)
    up, down = np.arange(1, n + 1) / n - x, x - np.arange(n) / n
    i, j = int(np.argmax(up)), int(np.argmax(down))
    return (up[i], x[i], (i + 1) / n) if up[i] >= down[j] else (down[j], x[j], j / n)


XS = np.sort(np.random.default_rng(12).uniform(0, 1, 20))
WORST, AT, LEVEL = error(XS)
grid = np.linspace(0, 1, 100001)
assert abs(np.max(np.abs(np.searchsorted(XS, grid, side="right") / 20 - grid)) - WORST) < 1e-4

LONG = np.random.default_rng(5).uniform(0, 1, 100000)
SIZES = [round(10 ** (1 + k / 5)) for k in range(21)]
ERR = [error(LONG[:n])[0] for n in SIZES]
assert SIZES[0] == 10 and SIZES[-1] == 100000
assert all(0.4 < e * math.sqrt(n) < 1.5 for n, e in zip(SIZES, ERR))

ALT = ("(a) A step function that rises from 0 to 1 in 20 steps, near the diagonal, with a thick vertical line at the "
       "largest distance. (b) A graph with logarithmic axes. Dots fall along a dashed line of slope minus one half from "
       "about 0.3 at 10 points to about 0.003 at 100,000 points. A horizontal line is at 1.")


@figure("p8-vcu-opening", size=(FULL, 1.95), panels=2, share=False, aspect="auto", alt=ALT)
def opening(a, b):
    a.axes(0, 1, 0, 1, xlabel="t", ylabel="", xticks=[1], yticks=[1], over=0.06)
    a.segment((0, 0), (1, 1), color="ink", width=0.5)
    edges = [0.0, *map(float, XS), 1.0]
    for k in range(21):
        a.segment((edges[k], k / 20), (edges[k + 1], k / 20), color="accent", width=1.2)
    for x in XS:
        a.segment((float(x), -0.025), (float(x), 0.025), color="ink", width=0.6)
    a.segment((AT, AT), (AT, LEVEL), color="ink", width=2.0)
    a.label((0.62, 0.8) if LEVEL < AT else (0.3, 0.75), "F_N", pos="center", color="accent")
    a.caption = "one sample"
    lg = math.log10
    b.axes(0.8, 5.1, -3, 0.15, xlabel="N", ylabel="", xticks=[1, 3, 5], xticklabels=["10", "10^3", "10^5"],
           yticks=[-2, -1, 0], yticklabels=["0.01", "0.1", "1"], origin=(0.8, -3), over=0.15)
    b.segment((1, 0), (5, 0), color="ink", width=1.0)
    b.segment((1, -0.5), (5, -2.5), color="ink", width=0.8, dash="dashed")
    for n, e in zip(SIZES, ERR):
        b.point((lg(n), lg(e)), color="accent", r=1.5)
    b.label((3, 0), "finite sets", pos="below", math=False, size="footnotesize")
    b.label((2, -1), "1/\\sqrt N", pos="above right", size="footnotesize")
    b.caption = "largest error"
