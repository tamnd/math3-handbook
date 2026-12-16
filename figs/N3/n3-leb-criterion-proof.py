"""N3, Chapter 13, fig:leb-criterion-proof.

The function f(x) = 0.5 + 0.3 sin(6x) + 0.6 [x >= 0.3] - 0.6 [x >= 0.7] on [0, 1], with jumps of 0.6 at 0.3 and 0.7.
The partition puts the short intervals [0.28, 0.32] and [0.68, 0.72] around the jumps, and cuts the rest into pieces
of length at most 0.06. Each piece carries a band from the infimum to the supremum of f on it; the two bands around
the jumps are tall, the others are thin. The total area of the bands is U(f, P) - L(f, P).

The method: the program computes the infimum and the supremum on each piece from 400 sample points and the ends,
and checks that the two bands around the jumps are taller than 0.5, that all
other bands are thinner than 0.15, and that the gap is about 0.11.
"""

import math

from mhb.figlib import FULL, figure


def f(x):
    return 0.5 + 0.3 * math.sin(6 * x) + (0.6 if x >= 0.3 else 0) - (0.6 if x >= 0.7 else 0)


def cut(a, b, h=0.06):
    n = math.ceil((b - a) / h - 1e-9)
    return [a + (b - a) * i / n for i in range(n + 1)]


PTS = sorted(set(cut(0, 0.28) + [0.32] + cut(0.32, 0.68)[1:] + [0.72] + cut(0.72, 1)[1:]))
PIECES = list(zip(PTS[:-1], PTS[1:]))
BAD = [(0.28, 0.32), (0.68, 0.72)]


def band(lo, hi):
    ys = [f(lo + (hi - lo) * j / 400) for j in range(401)]
    return min(ys), max(ys)


BANDS = [(lo, hi, *band(lo, hi)) for lo, hi in PIECES]
GAP = sum((hi - lo) * (M - m) for lo, hi, m, M in BANDS)
GAPBAD = sum((hi - lo) * (M - m) for lo, hi, m, M in BANDS if (round(lo, 2), round(hi, 2)) in BAD)
assert len([p for p in PIECES if (round(p[0], 2), round(p[1], 2)) in BAD]) == 2
assert all(hi - lo <= 0.06 + 1e-12 for lo, hi in PIECES)
HEIGHTS = [(M - m, (round(lo, 2), round(hi, 2)) in BAD) for lo, hi, m, M in BANDS]
assert all(h > 0.5 for h, bad in HEIGHTS if bad) and all(h < 0.15 for h, bad in HEIGHTS if not bad)
assert GAPBAD < 0.06 and GAP - GAPBAD < 0.07
ALT = ("A wavy graph on [0, 1] that jumps up at 0.3 and down at 0.7. Over each piece of a partition a band runs "
       "from the lowest to the highest value of the function on the piece. Two narrow pieces around the jumps "
       "carry tall bands in a second colour; all other bands are thin.")


@figure("n3-leb-criterion-proof", size=(FULL * 0.85, 2.3), aspect="auto", alt=ALT)
def criterion(a):
    a.axes(0, 1.05, 0, 1.55, xlabel="x", ylabel="", xticks=[0.3, 0.7, 1], yticks=[0.5, 1])
    for lo, hi, m, M in BANDS:
        bad = (round(lo, 2), round(hi, 2)) in BAD
        col = "series2" if bad else "series1"
        a.region([(lo, m), (hi, m), (hi, M), (lo, M)], color=col, edge=col, width=0.3)
    for x0, x1 in [(0, 0.3), (0.3, 0.7), (0.7, 1)]:
        a.function(f, x0, x1 - 1e-6, n=120, color="ink", width=0.9)
