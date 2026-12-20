"""P3, Chapter 11, fig:mconv-backward. The backward filtration of the strong law as shrinking information.

Panel (a) lists the 16 outcomes x_1 x_2 x_3 x_4 of four fair coins, ordered by (s_4, x_4, x_3, x_2, x_1). Column n
draws the cells of G_n = sigma(S_n, X_{n+1}, ..., X_4): two outcomes share a cell when they agree on S_n and on the
later coins. Each cell is labelled with E[X_1 | G_n] = S_n / n and shaded by it. The cells grow as n grows: G_n
forgets more about X_1. Panel (b) draws S_n / n for five runs of fair coins from numpy seed 12, for n up to 10^4 on a
log scale, with the mean 1/2 dashed. The program checks that each cell is a run of consecutive rows.
"""

from fractions import Fraction
from itertools import product

import numpy as np

from mhb.figlib import FULL, figure

OUT = sorted(product([0, 1], repeat=4), key=lambda w: (sum(w), w[3], w[2], w[1], w[0]))
COLS = {}
for n in range(1, 5):
    keys = [(sum(w[:n]),) + w[n:] for w in OUT]
    cells, start = [], 0
    for i in range(1, 17):
        if i == 16 or keys[i] != keys[start]:
            cells.append((start, i, Fraction(keys[start][0], n)))
            start = i
    assert len(set(keys)) == len(cells)
    COLS[n] = cells

rng = np.random.default_rng(12)
NMAX = 10_000
RUNS = [np.cumsum(rng.integers(0, 2, NMAX)) / np.arange(1, NMAX + 1) for _ in range(5)]
IDX = np.unique(np.round(np.logspace(0, 4, 400)).astype(int)) - 1

ALT = ("Two panels. (a) A table of 16 rows of four binary digits and four columns of boxes. In the first column each "
       "row has its own box with 0 or 1; to the right the boxes merge into fewer and taller boxes, labelled with "
       "fractions, until the last column has five boxes 0, 1/4, 1/2, 3/4, 1. (b) Five jagged paths that start "
       "spread between 0 and 1 and close in on a dashed line at one half as n grows on a log scale.")


def show(f):
    return str(f.numerator) if f.denominator == 1 else f"{f.numerator}/{f.denominator}"


@figure("p3-mconv-backward", size=(FULL, 2.5), panels=2, share=False, aspect="auto", alt=ALT)
def backward(a, b):
    a.view(-0.4, 4.6, -0.2, 17.4)
    for i, w in enumerate(OUT):
        a.text((0.05, 15.5 - i), "".join(map(str, w)), size="scriptsize")
    for n, cells in COLS.items():
        a.label((n + 0.05, 16.7), rf"n = {n}", pos="center", size="scriptsize")
        x0, x1 = n - 0.32, n + 0.42
        for s, t, v in cells:
            y0, y1 = 16 - t, 16 - s
            a.region([(x0, y0 + 0.08), (x1, y0 + 0.08), (x1, y1 - 0.08), (x0, y1 - 0.08)], color="series1",
                     k=0.92 - 0.45 * float(v), edge="series1", width=0.3)
            a.label((n + 0.05, (y0 + y1) / 2), show(v), pos="center", size="scriptsize")
    a.caption = r"the cells of $\mathcal{G}_n$ and $S_n / n$"
    b.axes(0, 4, 0, 1, xlabel="n", ylabel="S_n / n", xticks=[0, 1, 2, 3, 4],
           xticklabels=["1", "10", "100", "1000", "10^4"], yticks=[0.5, 1], over=0.04, zero="")
    b.segment((0, 0.5), (4, 0.5), color="muted", width=0.6, dash="dashed")
    for r in RUNS:
        b.curve([(float(np.log10(i + 1)), float(r[i])) for i in IDX], color="series1", width=0.5)
    b.caption = r"$S_n / n$ for five runs"
