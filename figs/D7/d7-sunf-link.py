"""D7, Chapter 7, fig:sunf-link. The incidence table of nine triples, and the link of S = {1, 2}. Checked: S lies in
five members, every other pair in at most two, and the link is {3}, ..., {7}."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure, style  # noqa: E402

from itertools import combinations  # noqa: E402

FAM = ["123", "124", "125", "126", "127", "147", "345", "367", "456"]
SETS = [frozenset(int(d) for d in s) for s in FAM]
assert len(set(SETS)) == 9
for p in combinations(range(1, 8), 2):
    d = sum(1 for s in SETS if set(p) <= s)
    assert d == 5 if p == (1, 2) else d <= 2
LINK = [s - {1, 2} for s in SETS if {1, 2} <= s]
assert LINK == [frozenset({i}) for i in range(3, 8)]

ALT = ("On the left a table with nine rows for the triples 123, 124, 125, 126, 127, 147, 345, 367, 456 and seven columns "
       "for the points. A dot shows that the point lies in the triple. The first five rows are shaded and have dots in "
       "the columns 1 and 2. On the right the same five rows without the columns 1 and 2: each has one dot, and the "
       "dots go down the diagonal from 3 to 7.")


def table(c, x0, cols, rows, names, shade):
    n, m = len(cols), len(rows)
    for i in range(m):
        if i in shade:
            c.region([(x0, -i), (x0 + n, -i), (x0 + n, -i - 1), (x0, -i - 1)], color="accent", k=style.REGION_STRONG)
        c.label((x0 - 0.25, -i - 0.5), names[i], pos="left", size="footnotesize", gap=1)
    for i in range(m + 1):
        c.segment((x0, -i), (x0 + n, -i), color="muted", width=style.CTRL)
    for j in range(n + 1):
        c.segment((x0 + j, 0), (x0 + j, -m), color="muted", width=style.CTRL)
    for j, p in enumerate(cols):
        c.label((x0 + j + 0.5, 0.5), str(p), pos="center", size="footnotesize")
        for i, s in enumerate(rows):
            if p in s:
                c.point((x0 + j + 0.5, -i - 0.5), color="accent" if i in shade and p < 3 else "ink", r=2)


@figure("d7-sunf-link", size=(FULL, 2.7), alt=ALT)
def draw(c):
    table(c, 0, range(1, 8), SETS, FAM, range(5))
    table(c, 12.5, range(3, 8), LINK, [r"\{%d\}" % min(s) for s in LINK], ())
    c.arrow((7.6, -2.5), (10.4, -2.5))
    c.label((9.0, -2.5), r"S = \{1, 2\}", pos="above", size="footnotesize")
