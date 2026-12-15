"""P1, Chapter 11, fig:clt-galton-board. The Galton board and the bell shape of its bins.

Panel (a): a board with 12 rows of pins; row r has r + 1 pins. A ball goes left or right at each pin with probability
1/2, so it lands in bin k after k steps to the right. The path drawn is the first path of the seed. Panel (b): the
counts of 1000 balls, simulated with numpy's default generator and the seed 1889, as bars, with the expected counts
1000 C(12, k) / 4096 as dots and 1000 times the normal density with the mean 6 and the variance 3 as a curve. The
program checks the counts 231 and 203 of bins 6 and 5 that the caption quotes, and that the path lands in bin 5.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style

ROWS, BALLS = 12, 1000
RNG = np.random.default_rng(1889)
COUNTS = np.bincount(RNG.integers(0, 2, size=(BALLS, ROWS)).sum(1), minlength=ROWS + 1)
PATH = RNG.integers(0, 2, size=ROWS)
assert COUNTS.sum() == BALLS and COUNTS[6] == 231 and COUNTS[5] == 203 and PATH.sum() == 5
EXPECT = [BALLS * math.comb(ROWS, k) / 2 ** ROWS for k in range(ROWS + 1)]

ALT = ("Two panels. (a) A triangle of pins, one at the top and 12 at the bottom, with the zigzag path of one ball "
       "from the top pin to a bin below the board. (b) Thirteen bars of counts, highest in the middle, with dots for "
       "the expected counts and a bell curve through them.")


@figure("p1-galton-board", size=(FULL, 2.6), panels=2, share=False, aspect="auto", ratios=(1, 1.25), alt=ALT)
def galton(a, b):
    a.view(-7, 7, -13.6, 1.2)
    for r in range(ROWS):
        for j in range(r + 1):
            a.point((j - r / 2, -r), color="muted", r=1.0)
    for k in range(ROWS + 2):
        a.segment((k - 6.5, -12.4), (k - 6.5, -13.4), color="muted", width=style.CONSTR)
    a.segment((-6.5, -13.4), (6.5, -13.4), color="muted", width=style.CONSTR)
    pts, x = [(0, 1.0), (0, 0.25)], 0.0
    for r in range(ROWS):
        x += 0.5 if PATH[r] else -0.5
        pts.append((x, -r - 0.75) if r < ROWS - 1 else (x, -12.9))
    a.path(pts, color="accent", width=style.VECTOR)
    a.point((x, -12.9), color="accent", r=1.8)
    a.caption = "12 rows of pins"
    b.axes(-0.6, 12.6, 0, 260, xlabel="k", ylabel="", xticks=[0, 3, 6, 9, 12], yticks=[100, 200], origin=(-0.6, 0),
           zero="", over=0.5)
    for k, c in enumerate(COUNTS):
        b.region([(k - 0.4, 0), (k - 0.4, c), (k + 0.4, c), (k + 0.4, 0)], color="muted", k=0.45)
    b.function(lambda t: BALLS * math.exp(-(t - 6) ** 2 / 6) / math.sqrt(6 * math.pi), -0.6, 12.6, color="accent",
               width=style.VECTOR)
    for k, e in enumerate(EXPECT):
        b.point((k, e), color="accent", r=1.3)
    b.caption = "1000 balls"
