"""D1, Chapter 4, fig:pigeons. Five objects sent into four boxes: some box receives two.

Five objects, the numbers 1 to 5, sit in a row above four boxes A, B, C, D. An arrow joins each object to its box;
the two arrows into box C and the box itself are in the accent colour. The method: the program fixes the map
1 -> A, 2 -> B, 3 -> C, 4 -> C, 5 -> D, checks that it has 5 objects and 4 boxes, finds the box with two objects
by counting, and checks by brute force that each of the 4^5 = 1024 maps from 5 objects to 4 boxes has a box with
at least two objects.
"""

from itertools import product

from mhb.figlib import FULL, figure, tint

MAP = {1: "A", 2: "B", 3: "C", 4: "C", 5: "D"}
BOXES = "ABCD"
FULLBOX = [b for b in BOXES if sum(1 for v in MAP.values() if v == b) >= 2]
assert len(MAP) == 5 and len(BOXES) == 4 and FULLBOX == ["C"]
assert all(max(f.count(b) for b in BOXES) >= 2 for f in product(BOXES, repeat=5))

ALT = ("Five dots labelled 1 to 5 in a row above four boxes labelled A, B, C and D. Arrows go from 1 to A, from 2 to "
       "B, from 3 to C, from 4 to C and from 5 to D. Box C, which receives the two arrows from 3 and 4, is "
       "highlighted.")

DX, BX, Y0, Y1, BW, BH = 0.75, 0.95, 1.1, 0.0, 0.55, 0.42


def obj(i):
    return ((i - 1) * DX, Y0)


def box(b):
    i = BOXES.index(b)
    return (0.5 * 4 * DX - 1.5 * BX + i * BX - 0.5 * DX, Y1)


@figure("d1-pigeons", size=(FULL * 0.7, 1.75), alt=ALT)
def pigeons(c):
    for b in BOXES:
        x, y = box(b)
        hot = b in FULLBOX
        c.rounded_rect(x - BW / 2, y - BH / 2, x + BW / 2, y + BH / 2, 0.06, color="accent" if hot else "ink",
                       width=1.2 if hot else 0.7, fill=tint("accent", 0.8) if hot else None)
        c.label((x, y - BH / 2), b, pos="below", size="footnotesize")
    for i, b in MAP.items():
        p = obj(i)
        x, y = box(b)
        hot = b in FULLBOX
        c.segment((p[0], p[1] - 0.06), (x + 0.08 * (i - 3) / 2, y + BH / 2 + 0.03), color="accent" if hot else "muted",
                  width=1.0 if hot else 0.6, arrow="->")
        c.point(p, r=2.4, color="accent" if hot else "ink")
        c.label(p, str(i), pos="above", size="footnotesize")
