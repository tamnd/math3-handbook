"""A15, Chapter 10, fig:onan-goursat. A subdirect product as cells in a square.

The program takes A = B = Z/8, A_0 = B_0 of order 2 and the bijection t -> -t of the quotient Z/4. It checks that the shaded
cells form a subgroup that maps onto both factors, and that it has one cell in each column and in each row."""

from mhb.figlib import figure

THETA = {i: -i % 4 for i in range(4)}
D = {(a, b) for a in range(8) for b in range(8) if b % 4 == THETA[a % 4]}
assert all(((a + c) % 8, (b + d) % 8) in D for a, b in D for c, d in D)
assert {a for a, _ in D} == {b for _, b in D} == set(range(8)) and len(D) == 16
CELLS = sorted({(a % 4, b % 4) for a, b in D})
assert CELLS == [(0, 0), (1, 3), (2, 2), (3, 1)]

ALT = ("A square that is divided into four columns and four rows. The first column is marked with A_0 below, and the lowest row "
       "with B_0 on the left. Braces for the whole sides have the labels A and B. Four of the sixteen cells are shaded: the cell "
       "at the lower left, with the letter D, and three cells on a falling diagonal in the other columns and rows.")


@figure("a15-onan-goursat", size=(3.2, 2.7), alt=ALT)
def goursat(c):
    for i, j in CELLS:
        c.region([(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)], k=0.7)
    for k in range(5):
        c.segment((k, 0), (k, 4), color="muted" if 0 < k < 4 else "ink", width=0.6 if 0 < k < 4 else 1.0)
        c.segment((0, k), (4, k), color="muted" if 0 < k < 4 else "ink", width=0.6 if 0 < k < 4 else 1.0)
    c.segment((0, 0), (1, 0), color="accent", width=2.4)
    c.segment((0, 0), (0, 1), color="accent", width=2.4)
    c.label((0.5, -0.02), "A_0", pos="below", color="accent")
    c.label((-0.02, 0.5), "B_0", pos="left", color="accent")
    c.brace((4, -0.62), (0, -0.62), "A")
    c.brace((-0.72, 0), (-0.72, 4), "B")
    c.label((0.5, 0.5), "D", pos="center")
