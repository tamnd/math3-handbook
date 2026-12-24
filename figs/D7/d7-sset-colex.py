"""D7, Chapter 6, fig:sset-colex. The first 20 triples in colex order, and the shadow of the first 15.

The method: the sets are sorted as binary numbers. The shadow is computed from its definition, and the program checks
that it consists of the first 14 pairs.
"""

import os
import sys
from itertools import combinations

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from ssetkit import colex, row  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

TRIPLES, PAIRS = colex(6, 3), colex(6, 2)
FIRST = TRIPLES[:15]
SHADOW = {p for t in FIRST for p in combinations(t, 2)}
assert len(TRIPLES) == 20 and FIRST[-1] == (2, 4, 6) and TRIPLES[15] == (3, 4, 6)
assert len(SHADOW) == 14 and SHADOW == set(PAIRS[:14]) and PAIRS[14] == (5, 6)
ALT = ("Left, the 20 triples of the numbers 1 to 6 in colex order as rows of points in two columns of ten rows. The "
       "first 15 rows are marked by color, from 123 to 246. Right, the 15 pairs in colex order in two columns. The "
       "first 14 rows are marked, and the last row 56 is not.")


@figure("d7-sset-colex", size=(FULL, 2.4), panels=2, alt=ALT)
def order(a, b):
    for c, sets, marked, high, cap in ((a, TRIPLES, set(FIRST), 10, "triples"), (b, PAIRS, SHADOW, 10, "pairs")):
        for j, s in enumerate(sets):
            x, y = 9.5 * (j // high), -(j % high)
            on = s in marked
            row(c, s, 6, x, y, 1, color="accent" if on else "ink", r=2.1)
            c.text((x - 1.3, y), str(j + 1), size="scriptsize", color="ink" if on else "muted")
        for h in range((len(sets) + high - 1) // high):
            for i in range(1, 7):
                c.label((9.5 * h + i - 1, 1.05), str(i), pos="center", size="scriptsize")
        c.caption = cap
