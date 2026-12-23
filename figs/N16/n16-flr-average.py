"""N16, Chapter 12, fig:flr-average. One random coloring of [0, 1024)^2 and its averages over the squares [0, n)^2.

The rule, fixed before the run: SplitMix64 with the seed 12, the number of the chapter; one number for each place, row
by row from below; the place is black if the top bit is 1. The program asserts the counts of the text and that each
average is within five standard deviations of 1/2.
"""

import math

from mhb.figlib import FULL, figure, tint

MASK = (1 << 64) - 1


def splitmix(seed):
    s = seed
    while True:
        s = (s + 0x9E3779B97F4A7C15) & MASK
        z = s
        z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & MASK
        z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & MASK
        yield z ^ (z >> 31)


N, SHOW = 1024, 32
g = splitmix(12)
BIT = [[next(g) >> 63 for _ in range(N)] for _ in range(N)]
SUMS = {}
for e in range(2, 11):
    n = 2**e
    SUMS[n] = sum(sum(row[:n]) for row in BIT[:n])
    assert abs(SUMS[n] / n**2 - 0.5) < 2.5 / n
assert SUMS[8] == 29 and SUMS[64] == 2080 and SUMS[1024] == 524114


def runs(row):
    """The maximal runs [i, k) of ones in a row."""
    out, i = [], 0
    while i < len(row):
        if row[i]:
            k = i
            while k < len(row) and row[k]:
                k += 1
            out.append((i, k))
            i = k
        else:
            i += 1
    return out


ALT = ("Left, a square of 32 by 32 cells, about half of them dark without a pattern, with the frames of three squares "
       "at the lower left corner. Right, nine dots for the averages, close to the line at the height one half, in a "
       "gray band that gets narrow from left to right.")


@figure("n16-flr-average", size=(FULL * 0.95, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def average(left, right):
    left.aspect = "equal"
    for j in range(SHOW):
        for i, k in runs(BIT[j][:SHOW]):
            left.region([(i, j), (k, j), (k, j + 1), (i, j + 1)], color="muted", k=0.35)
    left.polygon([(0, 0), (SHOW, 0), (SHOW, SHOW), (0, SHOW)], width=0.5)
    for n in (4, 8, 16):
        left.polygon([(0, 0), (n, 0), (n, n), (0, n)], color="accent", width=1.6)
        left.label((n, n), str(n), pos="above right", size="scriptsize", color="accent", halo=True, gap=2.5)
    xs = [2 + 8 * i / 80 for i in range(81)]
    band = [(x, 0.5 + 2.0**-x) for x in xs] + [(x, 0.5 - 2.0**-x) for x in reversed(xs)]
    right.path(band, color=None, closed=True, fill=tint("muted", 0.72), layer=1)
    right.segment((1.6, 0.5), (10.3, 0.5), color="muted", width=0.5)
    right.axes(1.6, 10.6, 0.22, 0.78, xlabel="n", ylabel="", xticks=[2, 4, 6, 8, 10],
               xticklabels=["4", "16", "64", "256", "1024"], yticks=[0.25, 0.5, 0.75],
               yticklabels=["0.25", "0.5", "0.75"], origin=(1.6, 0.22), over=0.0)
    for n, v in SUMS.items():
        right.point((math.log2(n), v / n**2), color="accent", r=2.0)
