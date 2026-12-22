"""A7, Chapter 3, fig:nart-structure. The eight idempotents of Z/360 as the corners of a cube.

Z/360 = Z/8 x Z/9 x Z/5. An idempotent is 1 or 0 in each factor, so it is a corner of a cube, and adding the
idempotents of disjoint corners walks along the edges. The program finds all idempotents by search, checks there are
eight, and checks the label of each corner against its residues mod 8, 9 and 5.
"""

from mhb.figlib import WIDE, figure, tint

IDEM = sorted(e for e in range(360) if e * e % 360 == e)
assert IDEM == [0, 1, 81, 136, 145, 216, 225, 280]
CORNER = {(e % 8 == 1, e % 9 == 1, e % 5 == 1): e for e in IDEM}
assert len(CORNER) == 8
assert all(e % m in (0, 1) for e in IDEM for m in (8, 9, 5))
assert CORNER[(1, 0, 0)] == 225 and CORNER[(0, 1, 0)] == 280 and CORNER[(0, 0, 1)] == 216

ALT = ("A cube drawn in perspective with a number at each corner. The bottom corner is 0 and the top corner is 1. The "
       "three corners next to 0 are 225, 280 and 216, the idempotents that are 1 in only one of Z/8, Z/9, Z/5. The "
       "three corners next to 1 are 145 = 225 + 280, 81 = 225 + 216 and 136 = 280 + 216.")

COL = "accent"
E = {0: (1.0, 0.0), 1: (0.0, 0.55), 2: (1.0, 0.55)}   # screen vectors for the three axes, drawn as up-left, up, up-right
DIRS = [(-0.9, 0.55), (0.0, 0.85), (0.9, 0.55)]


def at(bits):
    x = 1.6 + sum(b * d[0] for b, d in zip(bits, DIRS))
    y = 0.15 + sum(b * d[1] for b, d in zip(bits, DIRS))
    return (x, y)


@figure("a7-nart-structure", size=(WIDE * 0.75, 2.5), alt=ALT)
def structure(c):
    for bits in CORNER:
        for i in range(3):
            if not bits[i]:
                up = tuple(1 if j == i else b for j, b in enumerate(bits))
                c.segment(at(bits), at(up), color=tint(COL, 0.5), width=0.7)
    for bits, e in CORNER.items():
        n = sum(bits)
        side = "below" if n == 0 else ("above" if n == 3 else ("left" if at(bits)[0] < 1.6 else "right"))
        c.point(at(bits), str(e), pos=side, color=COL, hollow=n in (0, 3))
