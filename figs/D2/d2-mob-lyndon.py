"""D2, Chapter 9, fig:mob-lyndon. The six binary necklaces of length 4 and the three primitive ones.

The method: the program groups the 16 binary words of length 4 into classes under rotation, checks that there are 6
classes, that the classes of 0001, 0011 and 0111 have 4 rotations each, and that 0000, 0101 and 1111 have fewer. It
checks that the least word of each class with 4 rotations is a Lyndon word, smaller than its other rotations.
"""

import math
from itertools import product

from mhb.figlib import FULL, figure, style

WORDS = ["".join(w) for w in product("01", repeat=4)]


def rotations(w):
    return sorted({w[i:] + w[:i] for i in range(len(w))})


NECKLACES = sorted({tuple(rotations(w)) for w in WORDS})
assert len(NECKLACES) == 6 and sum(len(n) for n in NECKLACES) == 16
PRIMITIVE = [n[0] for n in NECKLACES if len(n) == 4]
assert PRIMITIVE == ["0001", "0011", "0111"]
assert all(n[0] < r for n in NECKLACES if len(n) == 4 for r in n[1:])
ORDER = ["0000", "0001", "0011", "0101", "0111", "1111"]
assert [n[0] for n in NECKLACES] == ORDER

ALT = ("Six circles of four beads each, for the necklaces 0000, 0001, 0011, 0101, 0111 and 1111, with black beads for "
       "1 and white beads for 0. The least word of each necklace is written above it, and its rotations are listed "
       "below it. The necklaces 0001, 0011 and 0111 have four rotations each and are coloured. The others have one "
       "or two rotations.")


@figure("d2-mob-lyndon", size=(FULL, 1.95), alt=ALT)
def lyndon(c):
    for k, n in enumerate(NECKLACES):
        w = n[0]
        x = 1.25 * k
        prim = len(n) == 4
        col = "series1" if prim else "muted"
        c.circle((x, 0), 0.38, color=col, width=style.VECTOR)
        for i, b in enumerate(w):
            a = math.radians(90 - 90 * i)
            p = (x + 0.38 * math.cos(a), 0.38 * math.sin(a))
            fill = (col if prim else "ink") if b == "1" else "white"
            c.circle(p, 0.1, color=col if prim else "ink", width=style.VECTOR, fill=fill)
        c.label((x, 0.72), w, pos="center", size="footnotesize", math=False, color="series1" if prim else "ink")
        for j, r in enumerate(n):
            c.label((x, -0.72 - 0.24 * j), r, pos="center", size="scriptsize", math=False,
                    color="series1" if prim else "muted")
