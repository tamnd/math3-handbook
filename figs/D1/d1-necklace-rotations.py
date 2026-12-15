"""D1, Chapter 2, fig:necklace-rotations. The 16 words of length 4 in two colours, grouped into necklaces.

Each word is drawn as a ring of four beads, place 0 at the top and the places clockwise, a dark bead for 1 and a
white bead for 0. Each column is one necklace, a class of words under turns, with its size under it. The method: the
program forms all 16 words, groups them by the least word among their turns, and checks that there are 6 classes
with the sizes 1, 4, 4, 2, 4, 1, that the sizes add up to 16, and that 16 / 4 = 4 is not the number of classes.
"""

import math
from itertools import product

from mhb.figlib import FULL, figure, tint

N = 4
WORDS = ["".join(w) for w in product("01", repeat=N)]


def turns(w):
    return [w[-r:] + w[:-r] if r else w for r in range(len(w))]


CLASSES = {}
for w in WORDS:
    CLASSES.setdefault(min(turns(w)), set()).add(w)
KEYS = sorted(CLASSES)
SIZES = [len(CLASSES[k]) for k in KEYS]
assert KEYS == ["0000", "0001", "0011", "0101", "0111", "1111"]
assert SIZES == [1, 4, 4, 2, 4, 1] and sum(SIZES) == 16
assert len(KEYS) == 6 != 16 // N

ALT = ("Six columns, one for each necklace, each in a light box. Each word is a ring of four beads, dark for 1 and "
       "white for 0. Column 1: 0000, size 1. Column 2: the four turns of 0001, size 4. Column 3: the four turns of "
       "0011, size 4. Column 4: 0101 and 1010, size 2. Column 5: the four turns of 0111, size 4. Column 6: 1111, "
       "size 1. Under the columns: 1 + 4 + 4 + 2 + 4 + 1 = 16 words, 6 necklaces.")

DX = 0.82           # between two columns
DY = 0.5            # between two rings in a column
RR = 0.13           # the radius of a ring


def ring(c, x, y, w):
    c.circle((x, y), RR, color="muted", width=0.6)
    for i, b in enumerate(w):
        a = math.pi / 2 - i * 2 * math.pi / N
        c.circle((x + RR * math.cos(a), y + RR * math.sin(a)), 0.045, color="ink", width=0.6,
                 fill=tint("accent", 0.1) if b == "1" else "white")


@figure("d1-necklace-rotations", size=(FULL, 2.6), alt=ALT)
def necklaces(c):
    for k, key in enumerate(KEYS):
        x = k * DX
        ws = sorted(CLASSES[key], key=lambda w: turns(key).index(w))
        c.rounded_rect(x - 0.27, -3 * DY - 0.36, x + 0.27, 0.22, 0.08, color=None, fill=tint("muted", 0.9))
        for j, w in enumerate(ws):
            ring(c, x, -j * DY, w)
            c.label((x, -j * DY - RR - 0.04), r"\mathtt{" + w + "}", pos="below", size="scriptsize", color="muted")
        c.label((x, -3 * DY - 0.38), str(len(ws)), pos="below", color="accent")
    c.label((2.5 * DX, -3 * DY - 0.68), r"1 + 4 + 4 + 2 + 4 + 1 = 16", pos="below", size="footnotesize")
