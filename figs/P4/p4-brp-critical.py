"""P4, Chapter 8, fig:brp-critical. The survival of critical lines, and their size if they are alive.

(a) n P(Z_n > 0) from the iterates of f. (b) 20 000 lines with p_0 = p_2 = 1/2 from numpy seed 8, up to n = 100. The
program checks the number of lines that are alive against the exact probability, and the bars against the density.
"""

import math

import numpy as np

from _brp import bar
from mhb.figlib import FULL, figure

N, RUNS, WIDTH = 100, 20000, 0.5


def curve(f):
    s, out = 0.0, []
    for n in range(1, 1001):
        s = f(s)
        out.append(n * (1 - s))
    return out


GEO, BIN = curve(lambda s: 1 / (2 - s)), curve(lambda s: (1 + s * s) / 2)
assert abs(BIN[99] - 1.879) < 5e-4 and abs(BIN[999] - 1.983) < 5e-4 and 0.99 < GEO[999] < 1
assert np.all(np.diff(GEO) > 0) and np.all(np.diff(BIN[1:]) > 0)
rng = np.random.default_rng(8)
z = np.ones(RUNS, dtype=np.int64)
for _ in range(N):
    z = 2 * rng.binomial(z, 0.5)
ALIVE = z[z > 0] / 50
expected = RUNS * BIN[99] / 100
assert abs(len(ALIVE) - expected) < 3 * math.sqrt(expected)
BARS = [np.count_nonzero((ALIVE > WIDTH * i) & (ALIVE <= WIDTH * (i + 1))) / len(ALIVE) / WIDTH for i in range(10)]
for i, h in enumerate(BARS):
    p = math.exp(-WIDTH * i) - math.exp(-WIDTH * (i + 1))
    assert abs(h * WIDTH - p) < 4 * math.sqrt(p / len(ALIVE)) + 0.02, (i, h * WIDTH, p)

assert np.count_nonzero(ALIVE > 5) == 6 and ALIVE.max() == 7

if __name__ == "__main__":
    print("alive", len(ALIVE), "expected", round(expected, 1), "mean", ALIVE.mean(), "largest", ALIVE.max())

ALT = ("Two panels. (a) Two rising curves of n P(Z_n > 0) for n from 1 to 1000 on a log scale. One comes close to the "
       "dashed level 1, the other to the dashed level 2. (b) Ten bars of width 0.5 for the scaled sizes from 0 to 5, "
       "with the falling curve of the density e^{-x}. The bars become low as the curve does. The first bar is lower than "
       "the curve there, and the second one is higher.")


@figure("p4-brp-critical", size=(FULL, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def critical(a, b):
    a.axes(0, 3, 0, 2.1, xlabel="n", ylabel=r"n \, \mathbb{P}(Z_n > 0)", xticks=[0, 1, 2, 3],
           xticklabels=["1", "10", "10^2", "10^3"], yticks=[1, 2], over=0.2)
    ns = sorted({int(round(10 ** t)) for t in np.linspace(0, 3, 70)})
    for ys, col, level, name in ((GEO, "series2", 1, r"\text{geometric}"), (BIN, "series1", 2, r"p_0 = p_2 = \frac12")):
        a.path([(0, level), (3, level)], color="muted", width=0.5, dash="dashed")
        a.curve([(math.log10(n), ys[n - 1]) for n in ns], color=col, width=1.0)
        a.label((1.75, ys[55] - 0.09), name, pos="below right", size="footnotesize", color=col)
    a.caption = "log scale for $n$"
    b.axes(0, 5, 0, 1.0, xlabel=r"Z_{100}/50", ylabel="", xticks=[1, 2, 3, 4, 5], yticks=[0.5, 1], over=0.2)
    for i, h in enumerate(BARS):
        bar(b, WIDTH * i, WIDTH * (i + 1), h, "series1")
    b.curve([(float(x), math.exp(-x)) for x in np.linspace(0, 5, 80)], color="series2", width=1.0)
    b.label((1.0, math.exp(-1) + 0.05), "e^{-x}", pos="above right", size="footnotesize", color="series2")
    b.caption = "sizes of the lines alive at $n = 100$"
