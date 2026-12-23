"""G13, Chapter 9, fig:lbd-opening. The ideal P = (2, 1 + sqrt(-5)) and the multiples of its two generators."""

from math import sqrt

from mhb.figlib import FULL, figure

A, B = range(-6, 7), range(-2, 3)
LATTICE = [(c, d) for c in A for d in B]
P = {(c, d) for c, d in LATTICE if (c + d) % 2 == 0}
TWO = {(c, d) for c, d in LATTICE if c % 2 == 0 and d % 2 == 0}
W = {(c, d) for c, d in LATTICE if (c - d) % 6 == 0}
BIG = range(-30, 31)
assert TWO == {(2 * x, 2 * y) for x in BIG for y in BIG} & set(LATTICE)
assert W == {(x - 5 * y, x + y) for x in BIG for y in BIG} & set(LATTICE)      # (1 + sqrt(-5))(x + y sqrt(-5))
assert TWO < P and W < P
# in a block of 6 by 6 the ideal has 18 elements, of which 9 are in 2A and 6 in (1 + sqrt(-5))A
BLOCK = [(c, d) for c in range(6) for d in range(6)]
assert [sum(t) for t in zip(*((((c + d) % 2 == 0), c % 2 == d % 2 == 0, (c - d) % 6 == 0) for c, d in BLOCK))] == [18, 9, 6]

ALT = ("Two copies of a lattice with 13 columns and 5 rows. The elements of P are drawn as rings in a chessboard pattern, the other "
       "elements as small dots. On the left the rings in every second row and column are filled: the multiples of 2. On the right "
       "every sixth element of a row is filled, one step further in the next row: the multiples of 1 + sqrt(-5).")


@figure("g13-lbd-opening", size=(FULL, 2.15), panels=2, alt=ALT)
def opening(*cs):
    h = sqrt(5)
    for c, marked, gen, name, tex in ((cs[0], TWO, (2, 0), "2", "2A"),
                                      (cs[1], W, (1, 1), r"1 + \sqrt{-5}", r"(1 + \sqrt{-5})A")):
        for q in LATTICE:
            p = (q[0], q[1] * h)
            if q in marked:
                c.point(p, color="accent", r=2.9)
            elif q in P:
                c.point(p, color="muted", r=2.2, hollow=True)
            else:
                c.point(p, color="light", r=1.0)
        c.label((gen[0], gen[1] * h), name, pos="above", size="footnotesize", gap=4.5)
        c.label((0, 0), "0", pos="above", size="footnotesize", gap=4.5)
        c.label((0, -2 * h), tex, pos="below", size="small", gap=9)
