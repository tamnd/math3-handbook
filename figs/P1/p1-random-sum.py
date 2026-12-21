"""P1, Chapter 8, fig:ce-random-sum. A sum with a random number of terms: the die and the coins.

Roll a fair die to get N, toss a fair coin N times, and let H be the number of heads, the sum of N indicators.
Panel (a): six games from a fixed seed, one row each, with N squares, filled for a head, and the total H at the
right. Panel (b): the law P(H = h) = (1/6) sum_n C(n, h) 2^(-n) for h = 0, ..., 6, with the mean 7/4 marked by a
triangle. The program checks that the law sums to 1, has the mean 7/4 and the variance 77/48, as Wald's identity
says.
"""

from fractions import Fraction as Fr
from math import comb

import numpy as np

from mhb.figlib import FULL, figure, style, tint

LAW = [sum(Fr(comb(n, h), 6 * 2 ** n) for n in range(1, 7)) for h in range(7)]
MEAN = sum(h * p for h, p in enumerate(LAW))
VAR = sum(h * h * p for h, p in enumerate(LAW)) - MEAN ** 2
assert sum(LAW) == 1 and MEAN == Fr(7, 4) and VAR == Fr(77, 48)
assert VAR == Fr(7, 2) * Fr(1, 4) + Fr(1, 4) * Fr(35, 12)
rng = np.random.default_rng(6)
GAMES = []
for _ in range(6):
    n = int(rng.integers(1, 7))
    GAMES.append([int(t) for t in rng.integers(0, 2, n)])
assert all(1 <= len(g) <= 6 for g in GAMES)

ALT = ("Two panels. (a) Six rows of small squares, of different lengths from 1 to 6, some filled and some empty; "
       "at the right of each row, the number of filled squares. (b) Bars over h = 0 to 6, highest at 1, falling to "
       "almost nothing at 6, with a triangle under the axis at 7/4.")


@figure("p1-random-sum", size=(FULL, 2.3), panels=2, share=False, ratios=(1, 1.2), aspect="auto", alt=ALT)
def random_sum(a, b):
    a.aspect = "equal"
    s = 0.36
    for i, g in enumerate(GAMES):
        y = 5 - i
        for j, t in enumerate(g):
            x = j * 0.5
            a.polygon([(x, y), (x + s, y), (x + s, y + s), (x, y + s)],
                      fill="accent" if t else "white", color="accent" if t else "ink", width=0.5)
        a.label((-0.1, y + s / 2), f"N = {len(g)}", pos="left", size="scriptsize", color="muted")
        a.label((3.3, y + s / 2), f"H = {sum(g)}", pos="right", size="scriptsize")
    a.caption = "six games"
    b.axes(-0.5, 6.5, 0, 0.36, xlabel="h", ylabel="", xticks=list(range(7)), yticks=[0.1, 0.2, 0.3],
           origin=(-0.5, 0))
    for h, p in enumerate(LAW):
        b.polygon([(h - 0.3, 0), (h + 0.3, 0), (h + 0.3, float(p)), (h - 0.3, float(p))],
                  fill=tint("accent", 0.55), color="accent", width=0.5)
    b.polygon([(1.75, -0.083), (1.63, -0.113), (1.87, -0.113)], fill="ink", color="ink", width=0.4)
    b.label((1.9, -0.098), r"\text{mean } \tfrac74", pos="right", size="scriptsize")
    b.caption = r"$\mathbb{P}(H = h)$"
