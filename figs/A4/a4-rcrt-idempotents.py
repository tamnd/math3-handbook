"""A4, Chapter 7, fig:rcrt-idempotents. The eight idempotents of Z/30 as the corners of a cube.

By the Chinese remainder theorem Z/30 is Z/2 x Z/3 x Z/5, and an idempotent of a product has an idempotent in each
place. The idempotents of a field are 0 and 1, so the idempotents of Z/30 are the eight triples of zeros and ones.
The corner (a, b, c) of the unit cube carries the class e with e = a mod 2, e = b mod 3 and e = c mod 5. The program
lists the e in Z/30 with e^2 = e, and checks that they are exactly the classes of the eight corners.
"""

from itertools import product

from mhb.figlib import WIDE, figure

IDEM = [e for e in range(30) if e * e % 30 == e]
CORNER = {}
for t in product((0, 1), repeat=3):
    (e,) = [k for k in range(30) if (k % 2, k % 3, k % 5) == t]
    CORNER[t] = e
assert sorted(CORNER.values()) == IDEM == [0, 1, 6, 10, 15, 16, 21, 25]

ALT = ("A cube drawn in perspective with its eight corners labelled. The axes are the remainders modulo 2, 3 and 5. "
       "The corner 000 is 0, the corner 111 is 1. The corners next to 0 are 15 (100), 10 (010) and 6 (001). The "
       "corners next to 1 are 16 (011), 21 (101) and 25 (110).")

DX, DY = (1.6, 0.0), (0.7, 0.5)
DZ = (0.0, 1.3)


def at(t):
    a, b, cc = t
    return (a * DX[0] + b * DY[0] + cc * DZ[0], a * DX[1] + b * DY[1] + cc * DZ[1])


@figure("a4-rcrt-idempotents", size=(WIDE, 2.4), alt=ALT)
def idempotents(c):
    for t in CORNER:
        for i in range(3):
            if t[i] == 0:
                u = list(t)
                u[i] = 1
                c.segment(at(t), at(tuple(u)), color="muted", width=0.6)
    for t, e in CORNER.items():
        ends = e in (0, 1)
        c.point(at(t), color="accent" if ends else "ink", r=2.2)
        side = "left" if t[0] == 0 else "right"
        top, low = ("above left", "below right") if t[0] != t[1] else ("above " + side, "below " + side)
        c.label(at(t), rf"{e}", pos=top, size="footnotesize")
        c.label(at(t), "".join(map(str, t)), pos=low, size="scriptsize", color="muted")
