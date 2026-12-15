"""D3, Chapter 6, fig:ecol-tait. A Tait coloring of the prism from a coloring of its faces by pairs of bits.

The prism has the inner triangle 0, 1, 2, the outer triangle 3, 4, 5 and the spokes i, i + 3. Its faces are the inner
triangle T, the outer face O, and three quadrilaterals Q0, Q1, Q2, with Qi bounded by the spokes at i and i + 1. The
faces get the pairs of bits T = O = 00, Q0 = 01, Q1 = 10, Q2 = 11, and each edge gets the sum, by bits modulo 2, of
the two faces on its sides. The method: the program checks that adjacent faces have different pairs, that no edge
gets 00, and that the three nonzero sums give a proper edge coloring with three colors.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import ecolor, key, proper_edge, ring  # noqa: E402

from mhb.figlib import figure  # noqa: E402

POS = ring(3, 0.42, start=90.0) + ring(3, 1.25, start=90.0)
FACE = {"T": 0b00, "O": 0b00, "Q0": 0b01, "Q1": 0b10, "Q2": 0b11}
SIDES = {}
for i in range(3):
    j = (i + 1) % 3
    SIDES[key((i, j))] = ("T", f"Q{i}")
    SIDES[key((i + 3, j + 3))] = (f"Q{i}", "O")
    SIDES[key((i, i + 3))] = (f"Q{(i - 1) % 3}", f"Q{i}")
assert all(FACE[f] != FACE[g] for f, g in SIDES.values())
COL = {e: FACE[f] ^ FACE[g] for e, (f, g) in SIDES.items()}
assert len(COL) == 9 and 0 not in COL.values() and proper_edge(COL)


def centroid(vs):
    return (sum(POS[v][0] for v in vs) / len(vs), sum(POS[v][1] for v in vs) / len(vs))


LABELS = {"T": (0.0, 0.0), "O": (1.15, 0.95)}
LABELS |= {f"Q{i}": centroid([i, (i + 1) % 3, (i + 1) % 3 + 3, i + 3]) for i in range(3)}

ALT = ("A triangular prism drawn in the plane: a small triangle inside a large one, with three spokes joining their "
       "corners. The faces carry pairs of bits: 00 in the small triangle and in the outer face, and 01, 10, 11 in "
       "the three four-sided faces. Each edge has the color of the sum of the two faces on its sides, and the three "
       "colors meet at every dot.")


@figure("d3-ecol-tait", size=(2.4, 2.1), alt=ALT)
def tait(c):
    for e, x in COL.items():
        ecolor(c, POS[e[0]], POS[e[1]], x)
    for p in POS:
        c.point(p, r=2.4)
    for f, p in LABELS.items():
        c.label(p, f"{FACE[f]:02b}", pos="center", math=False)
