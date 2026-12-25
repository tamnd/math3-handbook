"""D5, Chapter 6, fig:cycc-ideals. The eight binary cyclic codes of length 7, ordered by inclusion.

The code of g1 contains the code of g2 when g1 divides g2. The program multiplies the three factors of x^7 - 1 and checks
the products that the labels show.
"""

from mhb.figlib import FULL, figure


def mul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        a, b = a << 1, b >> 1
    return r


A, B, C = 0b11, 0b1011, 0b1101
assert mul(A, C) == 0b10111 and mul(A, B) == 0b11101 and mul(B, C) == 0b1111111
assert mul(A, mul(B, C)) == 0b10000001

NODES = {
    (): ((0, 3), "1", 7),
    (0,): ((-2.6, 2), "1+x", 6),
    (1,): ((0, 2), "1+x+x^3", 4),
    (2,): ((2.6, 2), "1+x^2+x^3", 4),
    (0, 1): ((-2.6, 1), "1+x^2+x^3+x^4", 3),
    (0, 2): ((0, 1), "1+x+x^2+x^4", 3),
    (1, 2): ((2.6, 1), r"1+x+\cdots+x^6", 1),
    (0, 1, 2): ((0, 0), "x^7-1", 0),
}
DEG = (1, 3, 3)
assert all(dim == 7 - sum(DEG[i] for i in k) for k, (_, _, dim) in NODES.items())

ALT = ("Eight boxes in four rows, each with a polynomial and a dimension. At the top is 1 with dimension 7. Below it are "
       "1 + x with 6, 1 + x + x^3 with 4 and 1 + x^2 + x^3 with 4. In the third row are 1 + x^2 + x^3 + x^4 with 3, "
       "1 + x + x^2 + x^4 with 3 and 1 + x + ... + x^6 with 1. At the bottom is x^7 - 1 with 0. Twelve lines join each "
       "box to the boxes with one factor more.")


@figure("d5-cycc-ideals", size=(FULL * 0.9, 3.0), alt=ALT)
def draw(c):
    hw, hh = 0.92, 0.29
    lines = 0
    for k, ((x, y), _, _) in NODES.items():
        for m, ((u, v), _, _) in NODES.items():
            if len(m) == len(k) + 1 and set(k) < set(m):
                c.segment((x, y - hh), (u, v + hh), color="muted", width=0.7)
                lines += 1
    assert lines == 12
    for (x, y), g, dim in NODES.values():
        c.rounded_rect(x - hw, y - hh, x + hw, y + hh, 0.06, color="ink", width=0.7)
        c.label((x, y + 0.12), g, pos="center", size="scriptsize", gap=0)
        c.label((x, y - 0.13), rf"\dim {dim}", pos="center", size="scriptsize", gap=0, color="accent")
