"""F13, Chapter 6, fig:indp-relatively-large. A colouring of the pairs of 1 to 6 with exactly two homogeneous triples.
"""

import math
from itertools import combinations

from mhb.figlib import FULL, figure

PAIRS = list(combinations(range(1, 7), 2))
WANT = [(2, 4, 6), (4, 5, 6)]


def triples(thick):
    return [t for t in combinations(range(1, 7), 3) if len({p in thick for p in combinations(t, 2)}) == 1]


# the first colouring in the order of the subsets for which exactly the two wanted triples have one colour
THICK = next(s for k in range(16) for s in map(set, combinations(PAIRS, k))
             if triples(s) == WANT and {(2, 4), (2, 6), (4, 6)} <= s)
assert triples(THICK) == WANT and (4, 5) in THICK and (5, 6) in THICK

HI = 2.3
WIDE = FULL * 0.75
ALT = ("Six points on a circle with the numbers 1 to 6, and a line between any two of them. Some lines are thick and the others are thin. "
       "The lines from 2 to 4, from 4 to 6 and from 2 to 6 are thick. The lines from 5 to 4 and to 6 are thick too. No other "
       "triangle has three thick or three thin sides.")


@figure("f13-indp-relatively-large", size=(WIDE, HI), alt=ALT)
def relatively_large(c):
    W, H = (WIDE - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    r = 2.25
    at = {i: (W / 2 + r * math.cos(math.pi * (2 / 3 - (i - 1) / 3)), H / 2 + r * math.sin(math.pi * (2 / 3 - (i - 1) / 3)))
          for i in range(1, 7)}
    for p, q in PAIRS:
        thick = (p, q) in THICK
        c.segment(at[p], at[q], color="accent" if thick else "ink", width=2.0 if thick else 0.5)
    for i, (x, y) in at.items():
        c.point((x, y), r=2.4)
        k = 1 + 0.33 / r
        c.label((W / 2 + (x - W / 2) * k, H / 2 + (y - H / 2) * k), str(i), pos="center", size="small")
