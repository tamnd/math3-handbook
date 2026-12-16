"""A4, Chapter 7, fig:rcrt-not-coprime. The map from Z/4 to Z/2 x Z/2 is not onto.

The ideals (2) and (2) of Z are not coprime, and the map k -> (k mod 2, k mod 2) sends 0 and 2 to (0, 0) and 1 and 3
to (1, 1). The cells (0, 1) and (1, 0) are missed. The two rings have four elements each, but they are not
isomorphic: 1 has additive order 4 in Z/4, and every element of Z/2 x Z/2 has additive order at most 2. The program
computes the map and the additive orders.
"""

from mhb.figlib import WIDE, figure, tint

IMG = {k: (k % 2, k % 2) for k in range(4)}
assert set(IMG.values()) == {(0, 0), (1, 1)}
assert max(next(n for n in range(1, 5) if n * k % 4 == 0) for k in range(4)) == 4
assert all(2 * a % 2 == 0 and 2 * b % 2 == 0 for a in (0, 1) for b in (0, 1))

ALT = ("Left: the four elements of Z/4 in a column, 0 and 2 above 1 and 3. Right: a 2 by 2 grid of the pairs of Z/2 x Z/2. "
       "Arrows send 0 and 2 to the cell (0, 0) and 1 and 3 to the cell (1, 1). The cells (0, 1) and (1, 0) get no "
       "arrow and are left blank. The arrows from 1 and 3 run below the grid into the cell (1, 1).")

S = 0.7
GX = 2.2           # the left edge of the grid
YK = {0: 1.25, 2: 0.85, 1: -0.25, 3: -0.65}    # the heights of the elements of Z/4


@figure("a4-rcrt-not-coprime", size=(WIDE, 2.2), alt=ALT)
def not_coprime(c):
    for k, y in YK.items():
        c.point((0, y), color="ink", r=1.9)
        c.label((0, y), str(k), pos="left", size="footnotesize")
    c.label((-0.1, 1.6), r"\mathbb{Z}/4", pos="above", size="footnotesize")
    for a in (0, 1):
        for b in (0, 1):
            x, y = GX + b * S, (1 - a) * S
            hit = (a, b) in IMG.values()
            c.path([(x, y), (x + S, y), (x + S, y + S), (x, y + S)], closed=True, color="muted", width=0.4,
                   fill=tint("accent", 0.55) if hit else None)
            c.label((x + S / 2, y + S / 2), f"({a}, {b})", pos="center", size="scriptsize", gap=0)
    c.label((GX + S, 2 * S + 0.2), r"\mathbb{Z}/2 \times \mathbb{Z}/2", pos="above", size="footnotesize")
    for k, y in YK.items():
        if IMG[k] == (0, 0):
            c.arrow((0.12, y), (GX - 0.04, 1.5 * S), color="muted", width=0.5)
        else:
            c.arrow((0.12, y), (GX + 1.5 * S, -0.04), color="muted", width=0.5)
