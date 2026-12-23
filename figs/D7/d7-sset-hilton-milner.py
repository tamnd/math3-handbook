"""D7, Chapter 6, fig:sset-hilton-milner. The star and the family of Hilton and Milner for n = 7 and k = 3.

The method: both families are built from their definitions, and each member is a row of seven places. The program
checks that both are intersecting, that the sizes are 15 and 13, and that the second one has no common element.
"""

import os
import sys
from itertools import combinations

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from ssetkit import level, row  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

STAR = [s for s in level(7, 3) if 1 in s]
BASE = (2, 3, 4)
SECOND = [s for s in STAR if set(s) & set(BASE)] + [BASE]
for f in (STAR, SECOND):
    assert all(set(a) & set(b) for a, b in combinations(f, 2))
assert len(STAR) == 15 and len(SECOND) == 13 and not set.intersection(*map(set, SECOND))
assert [s for s in STAR if s not in SECOND] == [(1, 5, 6), (1, 5, 7), (1, 6, 7)]
ALT = ("Two lists of triples of the numbers 1 to 7, each triple a row with three filled points in seven columns. Left, "
       "15 rows that all have the point in column 1. Right, 13 rows: twelve with the point in column 1 and one of the "
       "columns 2, 3, 4, and a last marked row with the columns 2, 3 and 4.")


@figure("d7-sset-hilton-milner", size=(FULL, 2.8), panels=2, alt=ALT)
def families(a, b):
    for c, f, cap in ((a, STAR, "15 triples"), (b, SECOND, "13 triples")):
        for i in range(1, 8):
            c.label((i, 1.0), str(i), pos="center", size="footnotesize")
        for j, s in enumerate(f):
            row(c, s, 7, 1, -j, 1, color="accent" if s == BASE else "ink", r=2.1)
        c.caption = cap
    for x in (0.4, 7.6):
        b.point((x, -14), r=0.1, color="white")
