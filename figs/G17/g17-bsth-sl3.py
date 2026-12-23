r"""G17, Chapter 6, fig:bsth-sl3.

The six elementary matrices of SL(3, Z) on a hexagon. The program checks which of them commute and that each one is the
commutator of its two neighbours in one of the two orders.
"""

import math

from mhb.figlib import figure

ORDER = [(1, 2), (1, 3), (2, 3), (2, 1), (3, 1), (3, 2)]
FILLED = {(1, 2), (2, 3), (3, 1)}


def elementary(i, j, s=1):
    return tuple(tuple(int(r == c) + s * int((r, c) == (i - 1, j - 1)) for c in range(3)) for r in range(3))


def mul(*ms):
    out = elementary(1, 2, 0)
    for m in ms:
        out = tuple(tuple(sum(out[r][k] * m[k][c] for k in range(3)) for c in range(3)) for r in range(3))
    return out


def commutator(p, q):
    return mul(elementary(*p), elementary(*q), elementary(*p, -1), elementary(*q, -1))


for k, p in enumerate(ORDER):
    before, after = ORDER[k - 1], ORDER[(k + 1) % 6]
    assert elementary(*p) in (commutator(before, after), commutator(after, before))
    for q in ORDER:
        commute = commutator(p, q) == elementary(1, 2, 0)
        assert commute == (q in (p, before, after, )) or (q == ORDER[(k + 3) % 6] and not commute)

ALT = ("A hexagon. Its corners are the matrices e12, e13, e23, e21, e31 and e32 in this order, and its sides are lines. The "
       "corners e12, e23 and e31 are filled dots, and the other three are hollow.")


@figure("g17-bsth-sl3", size=(3.0, 1.9), alt=ALT)
def sl3(c):
    c.view(-1.75, 1.75, -1.15, 1.15)
    spots = [(math.cos(math.radians(120 - 60 * k)), math.sin(math.radians(120 - 60 * k))) for k in range(6)]
    for k in range(6):
        c.path([spots[k], spots[(k + 1) % 6]], color="ink", width=0.9)
    for (i, j), p in zip(ORDER, spots):
        on = (i, j) in FILLED
        c.point(p, f"e_{{{i}{j}}}", pos="right" if p[0] > 0 else "left", color="accent" if on else "ink", hollow=not on, r=2.8,
                lcolor="ink", gap=6)
