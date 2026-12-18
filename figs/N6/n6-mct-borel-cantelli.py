"""N6, Chapter 6, fig:mct-borel-cantelli. How many arcs cover each point.

Arcs A_n are laid end to end around the circle [0, 1), the first from 0: A_n runs from c_(n-1) to c_n modulo 1,
with c_n the sum of the first n lengths. The count C_K(x) is the number of n <= K with x in A_n. Left: lengths 1/n^2
for K = 5, 20, 60, where C_K <= 2. Right: lengths 1/n for K = 5, 20, 60, where C_K takes the two whole numbers
next to the harmonic sum H_K, which grows like ln K.

The program computes C_K on a grid from the definition, checks the bounds, and checks that the mean of C_K over
[0, 1) is the total length.
"""

import math

from mhb.figlib import FULL, figure

KS = (5, 20, 60)
COLOURS = ["series1", "series2", "series3"]
DASH = ["dotted", "dashed", "solid"]
GRID = 6000


def counts(length, K):
    c, cuts = 0.0, []
    for n in range(1, K + 1):
        cuts.append((c, c + length(n)))
        c += length(n)
    out = []
    for i in range(GRID):
        x = (i + 0.5) / GRID
        k = 0
        for a, b in cuts:
            k += sum(1 for j in range(int(a) - 1, int(b) + 2) if a <= x + j < b)
        out.append(k)
    return out, c


LEFT, RIGHT = [], []
for K in KS:
    left_counts, total_sq = counts(lambda n: 1 / n ** 2, K)
    right_counts, total_h = counts(lambda n: 1 / n, K)
    assert max(left_counts) == 2 and min(left_counts) == 1 and total_sq < math.pi ** 2 / 6
    assert abs(sum(left_counts) / GRID - total_sq) < 2 * K / GRID
    assert abs(sum(right_counts) / GRID - total_h) < 2 * K / GRID
    assert set(right_counts) <= {math.floor(total_h), math.ceil(total_h)}
    LEFT.append(left_counts)
    RIGHT.append(right_counts)


def steps(vals):
    pts, prev = [], None
    for i, v in enumerate(vals):
        x = i / GRID
        if v != prev:
            if prev is not None:
                pts.append((x, prev))
            pts.append((x, v))
            prev = v
    pts.append((1.0, prev))
    return pts


ALT = ("Two panels of step functions over the interval from 0 to 1, each for K = 5, 20 and 60. Left: each count is 2 "
       "on an interval from 0 and 1 after it; for K = 60 the step is at about 0.63. Right: the counts climb with K: 3 "
       "and 2 for K = 5, 4 and 3 for K = 20, 5 and 4 for K = 60.")


@figure("n6-mct-borel-cantelli", size=(FULL * 0.95, 1.8), panels=2, aspect="auto", alt=ALT)
def borel_cantelli(left, right):
    left.axes(0, 1.05, 0, 5.8, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[1, 2, 3, 4, 5], over=0.12)
    for i in range(3):
        left.path(steps(LEFT[i]), color=COLOURS[i], width=1.3, dash=DASH[i])
    left.caption = r"lengths $1/n^2$"
    right.axes(0, 1.05, 0, 5.8, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[1, 2, 3, 4, 5], over=0.12)
    for i in range(3):
        right.path(steps(RIGHT[i]), color=COLOURS[i], width=1.3, dash=DASH[i])
        right.label((0.25, RIGHT[i][0]), f"K = {KS[i]}", pos="above", size="footnotesize", color=COLOURS[i],
                    math=False)
    right.caption = r"lengths $1/n$"
