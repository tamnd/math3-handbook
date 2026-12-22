"""A10, Chapter 12, fig:dcat-not-split. The complex R/(x^2, y) -> R/(x, y^2), 1 -> y, and the class of Ext^2 in it.

The program checks in the bases 1, x and 1, y that the map is linear, and it finds the kernel and the cokernel.
"""

from mhb.figlib import FULL, figure

# monomials x^a y^b as pairs; the map is multiplication by y, followed by reduction modulo (x, y^2)
A, B = [(0, 0), (1, 0)], [(0, 0), (0, 1)]


def d(m):
    r = (m[0], m[1] + 1)
    return r if r in B else None


assert [d(m) for m in A] == [(0, 1), None]
assert [m for m in B if m not in [d(n) for n in A]] == [(0, 0)]

ALT = ("Two boxes. The left box is the module R modulo x squared and y, with the dots 1 above and x below and a colored "
       "arrow x from 1 to x. The right box is R modulo x and y squared, with the dots 1 above and y below and a colored "
       "arrow y from 1 to y. A black arrow d goes from the 1 of the left box to the y of the right box. The dot x is "
       "marked H 0, and the 1 of the right box is marked H 1.")


@figure("a10-dcat-not-split", size=(0.9 * FULL, 2.2), alt=ALT)
def not_split(c):
    for x, low, name in ((0, "x", r"R/(x^2, y)"), (5, "y", r"R/(x, y^2)")):
        c.rounded_rect(x - 0.95, -0.55, x + 0.95, 2.15, 0.2, color="muted", width=0.8)
        c.label((x, 2.45), name, pos="center", size="small")
        c.arrow((x, 1.45), (x, 0.18), color="accent", width=1.2)
        c.label((x, 0.8), low, pos="left" if x == 0 else "right", color="accent", size="small", gap=4)
        for y, t in ((1.6, "1"), (0, low)):
            ends = (low == "x") == (y == 0)
            c.point((x, y), r=3.0, color="accent" if ends else "ink")
            c.label((x + (-0.2 if x == 0 else 0.2), y), t, pos="left" if x == 0 else "right", size="small", gap=3)
    c.arrow((0.18, 1.54), (4.82, 0.06), width=1.1)
    c.label((2.5, 0.85), "d", pos="above right", size="small")
    c.label((-1.15, 0), r"H^0(X)", pos="left", color="accent")
    c.label((6.15, 1.6), r"H^1(X)", pos="right", color="accent")
