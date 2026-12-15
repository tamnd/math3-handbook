"""D3, Chapter 3, fig:fctr-opening. The round robin: a 1-factorization of K_6 in five colors.

The vertices 0, ..., 4 sit on a regular pentagon and the vertex 5 (the extra player) at its center. Round r pairs 5
with r, and i with j when i + j = 2r mod 5. The method: the program checks that each round is a perfect matching of
K_6 and that the five rounds use each of the 15 edges once.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import complete, edge, key, ring  # noqa: E402

from mhb.figlib import WIDE, figure, style  # noqa: E402

ROUNDS = [[(r, 5)] + [(i, j) for i in range(5) for j in range(i + 1, 5) if (i + j) % 5 == (2 * r) % 5]
          for r in range(5)]
assert all(sorted(v for e in m for v in e) == list(range(6)) for m in ROUNDS)
assert sorted(key(e) for m in ROUNDS for e in m) == sorted(key(e) for e in complete(6))

POS = dict(enumerate(ring(5, 1.0))) | {5: (0.0, 0.0)}
DASH = ["solid", "dashed", "dotted", "dash dot", "densely dashed"]

ALT = ("Five dots 0 to 4 on a regular pentagon and a dot 5 at its center; all 15 lines between them are drawn. The "
       "lines come in five colors and dash patterns, three of each. Each color is one round: the line from the center "
       "to the dot r and the two chords perpendicular to it.")


@figure("d3-fctr-opening", size=(WIDE * 0.42, 2.0), alt=ALT)
def opening(c):
    for r, m in enumerate(ROUNDS):
        for u, v in m:
            edge(c, POS[u], POS[v], color=f"series{r + 1}", width=style.CURVE, dash=DASH[r])
    for v, p in POS.items():
        c.point(p, str(v), pos="below right" if v == 5 else "auto", r=2.4)
