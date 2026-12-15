"""D3, Chapter 1, fig:kcon-ears. An ear decomposition of the Petersen graph, the ears numbered and colored.

The outer 5-cycle 0 1 2 3 4 is the cycle P0. The ears are P1 = 0 5 7 2, P2 = 1 6 8 3, P3 = 4 9 7, P4 = 9 6 and
P5 = 8 5. The method: the program checks that P0 is a cycle, that each ear is a path of the graph whose two ends lie
on the earlier ears and whose other vertices are new, and that the ears use each of the 15 edges once; their
number is m - n + 1 = 6.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import edge, key, petersen  # noqa: E402

from mhb.figlib import WIDE, figure, style  # noqa: E402

POS, EDGES = petersen(1.0, 0.5)
EARS = [[0, 1, 2, 3, 4, 0], [0, 5, 7, 2], [1, 6, 8, 3], [4, 9, 7], [9, 6], [8, 5]]
E = {key(e) for e in EDGES}
USED = [key((p[i - 1], p[i])) for p in EARS for i in range(1, len(p))]
assert sorted(USED) == sorted(E) and len(EARS) == len(E) - 10 + 1
seen = set(EARS[0])
for p in EARS[1:]:
    assert p[0] in seen and p[-1] in seen and p[0] != p[-1] and not seen & set(p[1:-1])
    seen |= set(p)
assert seen == set(range(10))
COLOR = ["ink"] + [f"series{i}" for i in range(1, 6)]

ALT = ("The Petersen graph: an outer pentagon 0 to 4, an inner five-pointed star 5 to 9, and five spokes. The "
       "outer pentagon is black and numbered 0. The other edges are colored in five colors and numbered 1 to 5: "
       "the path 0, 5, 7, 2 is 1, the path 1, 6, 8, 3 is 2, the path 4, 9, 7 is 3, the edge 9, 6 is 4 and the "
       "edge 8, 5 is 5.")


@figure("d3-kcon-ears", size=(WIDE * 0.5, 2.0), alt=ALT)
def ears(c):
    for i, p in enumerate(EARS):
        for j in range(1, len(p)):
            edge(c, POS[p[j - 1]], POS[p[j]], color=COLOR[i], width=style.CURVE)
        a, b = POS[p[len(p) // 2 - 1]], POS[p[len(p) // 2]]
        if i == 0:
            a, b = POS[2], POS[3]
        c.label(((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), str(i), pos="center", color=COLOR[i], size="footnotesize",
                halo=True)
    for v in range(10):
        c.point(POS[v], str(v), pos="auto" if v >= 5 else ("above" if v == 0 else "auto"), r=2.0,
                size="footnotesize")
