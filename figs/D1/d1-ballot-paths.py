"""D1, Chapter 3, fig:ballot-paths. The five ways to count 4 votes for A and 2 for B with A always ahead.

Each panel is a lattice path from (0, 0) to (4, 2), a step right for a vote for A and a step up for a vote for B,
with the diagonal y = x dashed and the word of the path under it. The method: the program lists all binom(6, 2) = 15
orders of the votes, keeps those whose points after the start all have x > y, checks that there are
(4 - 2)/(4 + 2) binom(6, 4) = 5 of them, and checks the ballot formula by the same listing for all b < a <= 8.
"""

from itertools import combinations
from math import comb

from mhb.figlib import FULL, figure


def orders(a, b):
    for places in combinations(range(a + b), b):
        w = ["A"] * (a + b)
        for i in places:
            w[i] = "B"
        yield "".join(w)


def ahead(w):
    x = y = 0
    for v in w:
        x, y = (x + 1, y) if v == "A" else (x, y + 1)
        if x <= y:
            return False
    return True


GOOD = sorted(w for w in orders(4, 2) if ahead(w))[::-1]
assert len(GOOD) == 5 == (4 - 2) * comb(6, 4) // 6
for a in range(1, 9):
    for b in range(a):
        assert sum(1 for w in orders(a, b) if ahead(w)) * (a + b) == (a - b) * comb(a + b, a)

ALT = ("Five small grids of 4 by 2 squares in a row. In each a path goes from the lower left corner to the upper "
       "right corner and stays strictly below the dashed diagonal after its first step. The words under the grids "
       "are " + ", ".join(GOOD) + ".")

U = 0.22


@figure("d1-ballot-paths", size=(FULL, 1.1), panels=5, alt=ALT)
def ballots(*panels):
    for c, w in zip(panels, GOOD):
        for x in range(5):
            c.segment((x * U, 0), (x * U, 2 * U), color="light", width=0.4)
        for y in range(3):
            c.segment((0, y * U), (4 * U, y * U), color="light", width=0.4)
        c.segment((0, 0), (2.3 * U, 2.3 * U), color="muted", width=0.6, dash="dashed")
        pts = [(0, 0)]
        for v in w:
            x, y = pts[-1]
            pts.append((x + U, y) if v == "A" else (x, y + U))
        c.path(pts, color="accent", width=1.6)
        c.point((0, 0), r=1.6)
        c.point(pts[-1], r=1.6)
        c.caption = r"$\mathrm{" + w + "}$"
