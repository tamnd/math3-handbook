"""D4, Chapter 1, fig:fmm-tournament-search. The search for tournaments with property S_2.

Panel (a) draws the first tournament with S_2 that the search alg:fmm-tournament-search of examples/D4/tournament
meets on 7 players: the players 0 to 6 beat {2, 5, 6}, {0, 4, 6}, {1, 3, 6}, {0, 1, 5}, {0, 2, 3}, {1, 2, 4} and
{3, 4, 5}. The program checks S_2 and finds a map onto the quadratic residue tournament. Panel (b) is numpy seed 1:
for each n from 7 to 25 it draws 4000 random tournaments and plots the fraction with S_2 (dots), against the lower
bound 1 - C(n, 2)(3/4)^(n-2) of the union bound where it is positive (line). The program checks that each dot lies
above the line.
"""

import math
from itertools import combinations, permutations

import numpy as np

from mhb.figlib import FULL, figure

FIRST = [{2, 5, 6}, {0, 4, 6}, {1, 3, 6}, {0, 1, 5}, {0, 2, 3}, {1, 2, 4}, {3, 4, 5}]
for i in range(7):
    for j in range(7):
        if i != j:
            assert (j in FIRST[i]) != (i in FIRST[j])
for i, j in combinations(range(7), 2):
    assert any(i in FIRST[w] and j in FIRST[w] for w in range(7))
QR = [{(i + d) % 7 for d in (1, 2, 4)} for i in range(7)]
ISO = next(s for s in permutations(range(7)) if all({s[j] for j in FIRST[i]} == QR[s[i]] for i in range(7)))

rng = np.random.default_rng(1)
SAMPLES = 4000
FRAC = []
for n in range(7, 26):
    hits = 0
    iu = np.triu_indices(n, 1)
    for _ in range(SAMPLES):
        up = rng.integers(0, 2, size=len(iu[0]))
        b = np.zeros((n, n), dtype=np.int64)
        b[iu] = up
        b[(iu[1], iu[0])] = 1 - up
        common = b.T @ b          # common[i, j] = number of players who beat both i and j
        np.fill_diagonal(common, 1)
        hits += bool((common > 0).all())
    FRAC.append((n, hits / SAMPLES))


def lower(n):
    return 1 - n * (n - 1) / 2 * 0.75 ** (n - 2)


for n, f in FRAC:
    assert f >= lower(n) - 0.02
POS = [(math.sin(2 * math.pi * i / 7), math.cos(2 * math.pi * i / 7)) for i in range(7)]


def shrink(p, q, gap=0.13):
    dx, dy = q[0] - p[0], q[1] - p[1]
    d = math.hypot(dx, dy)
    return (p[0] + dx * gap / d, p[1] + dy * gap / d), (q[0] - dx * gap / d, q[1] - dy * gap / d)


ALT = ("Two panels. (a) Seven dots on a circle with an arrow for each of the 21 games of the first tournament with "
       "property S_2 that the search finds. (b) Dots for the fraction of random tournaments with S_2, rising from "
       "near 0 at n = 7 to about 0.7 at n = 25, above a curve for the bound of the union bound, which is positive "
       "from n = 21 on.")


@figure("d4-fmm-tournament-search", size=(FULL, 2.3), panels=2, share=False, aspect="auto", ratios=(1, 1.5), alt=ALT)
def search(a, b):
    for i in range(7):
        for j in FIRST[i]:
            p, q = shrink(POS[i], POS[j])
            a.arrow(p, q, color="muted", width=0.6)
    for i, p in enumerate(POS):
        a.point(p, str(i), pos=math.degrees(math.atan2(p[1], p[0])), r=2.2)
    a.caption = "the first one on 7 players"
    b.axes(5, 26, 0, 10, xlabel="n", ylabel="", xticks=[7, 10, 15, 20, 25], yticks=[5, 10],
           yticklabels=["0.5", "1"], origin=(5, 0), zero="", over=0.8)
    b.polyline([(x / 10, 10 * lower(x / 10)) for x in range(205, 261)], color="series2", width=1.0)
    for n, f in FRAC:
        b.point((n, 10 * f), color="series1", r=1.6)
    b.caption = r"fraction with $S_2$, and the union bound"
