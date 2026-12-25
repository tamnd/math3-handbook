"""D7, Chapter 7, fig:sunf-random-parts. A random partition of a 6 by 6 grid into six parts, the neighbor pairs inside
one part, and three of them from three different parts. Checked: there are 60 neighbor pairs, at least three parts
hold a pair, and the three marked pairs are pairwise disjoint."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure, style  # noqa: E402

import random  # noqa: E402

N, R = 6, 3
rng = random.Random(7)
PART = {(i, j): rng.randint(1, 2 * R) for j in range(N) for i in range(N)}
PAIRS = [((i, j), (i + 1, j)) for i in range(N - 1) for j in range(N)]
PAIRS += [((i, j), (i, j + 1)) for i in range(N) for j in range(N - 1)]
assert len(PAIRS) == 60
INSIDE = [e for e in PAIRS if PART[e[0]] == PART[e[1]]]
GOOD = {}
for e in INSIDE:
    GOOD.setdefault(PART[e[0]], e)
assert len(GOOD) >= R
MARK = [GOOD[k] for k in sorted(GOOD)[:R]]
assert len({p for e in MARK for p in e}) == 2 * R

ALT = ("A grid of six by six points. At each point stands a digit from 1 to 6, the number of its random part. Lines join "
       "neighboring points with the same digit. Three of the lines, for three different digits, are thick.")


@figure("d7-sunf-random-parts", size=(3.4, 2.7), alt=ALT)
def draw(c):
    c.grid(0, N - 1, 0, N - 1, 1.0)
    for e in INSIDE:
        m = e in MARK
        c.segment(*e, color="accent" if m else "ink", width=2.4 if m else 1.0)
    for p, k in PART.items():
        on = any(p in e for e in MARK)
        c.point(p, str(k), pos="above right", color="accent" if on else "ink")
