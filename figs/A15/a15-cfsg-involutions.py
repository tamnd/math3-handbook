"""A15, Chapter 11, fig:cfsg-involutions. The products of all pairs of involutions of A_5.

The program builds the 15 involutions, multiplies all pairs and counts the orders."""

from collections import Counter
from itertools import permutations

from mhb.figlib import figure, tint


def mul(p, q):
    return tuple(p[i] for i in q)


def order(p):
    k, q = 1, p
    while q != tuple(range(5)):
        k, q = k + 1, mul(p, q)
    return k


# an involution of A_5 fixes one letter; the three with the same fixed letter commute
inv = sorted((p for p in permutations(range(5)) if order(p) == 2 and sum(p[i] == i for i in range(5)) == 1),
             key=lambda p: (next(i for i in range(5) if p[i] == i), p))
assert len(inv) == 15
table = [[order(mul(u, v)) for v in inv] for u in inv]
assert Counter(k for row in table for k in row) == {1: 15, 2: 30, 3: 60, 5: 120}
assert all(Counter(row) == {1: 1, 2: 2, 3: 4, 5: 8} for row in table)
assert all((table[i][j] <= 2) == (i // 3 == j // 3) for i in range(15) for j in range(15))

ALT = ("A square of 15 by 15 cells with four colours, divided by thicker lines into 5 by 5 blocks of 3 by 3 cells. The 15 cells of "
       "the diagonal are black, for order 1. The other 30 cells of the five blocks on the diagonal have the dark colour of "
       "order 2. Outside of these blocks 60 cells have the lighter colour of order 3, and 120 cells are nearly white, for order "
       "5. A legend at the right, with the title order of uv, shows the four colours with the numbers 1, 2, 3 and 5.")

COLOR = {1: "ink", 2: "accent", 3: tint("accent", 0.55), 5: tint("accent", 0.9)}


@figure("a15-cfsg-involutions", size=(3.7, 2.8), alt=ALT)
def involutions(c):
    s = 0.176
    for i in range(15):
        for j in range(15):
            x, y = j * s, (14 - i) * s
            c.polygon([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], fill=COLOR[table[i][j]], color="white", width=0.4)
    for k in range(0, 16, 3):
        c.segment((k * s, 0), (k * s, 15 * s), width=0.8)
        c.segment((0, k * s), (15 * s, k * s), width=0.8)
    c.text((3.14, 1.96), "order of $uv$", size="footnotesize")
    for k, n in enumerate((1, 2, 3, 5)):
        y = 1.64 - 0.28 * k
        c.polygon([(2.95, y - s / 2), (2.95 + s, y - s / 2), (2.95 + s, y + s / 2), (2.95, y + s / 2)], fill=COLOR[n], width=0.5)
        c.text((3.3, y), str(n), size="footnotesize")
