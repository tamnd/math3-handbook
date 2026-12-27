"""A15, Chapter 1, fig:prim-blocks. The two block systems of the symmetries of a hexagon.

The program finds all partitions of the six corners into blocks of D_6 and checks that the two shown are the only ones
apart from the trivial ones."""

import math
from itertools import combinations

from mhb.figlib import FULL, figure

GROUP = [tuple((s * t + k) % 6 for t in range(6)) for s in (1, -1) for k in range(6)]


def is_block(b):
    return all(len({g[t] for t in b} & b) in (0, len(b)) for g in GROUP)


BLOCKS = [set(b) for r in range(1, 7) for b in combinations(range(6), r) if is_block(set(b))]
PAIRS, TRIPLES = [{0, 3}, {1, 4}, {2, 5}], [{0, 2, 4}, {1, 3, 5}]
assert len(set(GROUP)) == 12
assert [b for b in BLOCKS if 1 < len(b) < 6] == PAIRS + TRIPLES

POS = [(2 * math.cos(math.radians(60 * t)), 2 * math.sin(math.radians(60 * t))) for t in range(6)]
ALT = ("Two copies of a hexagon with the corners 0 to 5, counterclockwise from the corner 0 on the right. Left: three thick "
       "lines join the opposite corners 0 and 3, 1 and 4, 2 and 5. Right: a solid triangle with the filled corners 0, 2, 4 and "
       "a dashed triangle with the open corners 1, 3, 5.")


def hexagon(c, hollow):
    c.polygon(POS, color="muted", width=0.7)
    for t, p in enumerate(POS):
        c.point(p, str(t), pos=60 * t, hollow=t in hollow, r=2.6, size="footnotesize")


@figure("a15-prim-blocks", size=(FULL, 2.1), panels=2, alt=ALT)
def blocks(a, b):
    for s in PAIRS:
        i, j = sorted(s)
        a.segment(POS[i], POS[j], color="accent", width=1.6)
    hexagon(a, ())
    a.caption = "three blocks of two corners"
    for s, dash in zip(TRIPLES, ("solid", "dashed")):
        b.polygon([POS[t] for t in sorted(s)], color="accent", width=1.4, dash=dash)
    hexagon(b, (1, 3, 5))
    b.caption = "two blocks of three corners"
