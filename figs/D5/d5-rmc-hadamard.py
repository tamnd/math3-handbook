"""D5, Chapter 9, fig:rmc-hadamard. The Sylvester matrix of order 16 as dark and white cells.

The entry in row a and column x is (-1)^(a.x). The program builds the matrix by the recursion and checks that the rows
are orthogonal.
"""

from mhb.figlib import FULL, figure

H = [[1]]
for _ in range(4):
    H = [r + r for r in H] + [r + [-v for v in r] for r in H]
assert all(H[a][x] == (-1) ** bin(a & x).count("1") for a in range(16) for x in range(16))
assert all(sum(p * q for p, q in zip(H[a], H[b])) == (16 if a == b else 0) for a in range(16) for b in range(16))

ALT = ("A 16 by 16 grid with dark cells for the entries -1. The first row and the first column are white, and every other "
       "row has eight dark cells. The lower right quarter is the other three quarters with the colours exchanged.")


@figure("d5-rmc-hadamard", size=(FULL * 0.55, 2.9), alt=ALT)
def draw(c):
    for a, row in enumerate(H):
        for x, v in enumerate(row):
            c.polygon([(x, -a), (x + 1, -a), (x + 1, -a - 1), (x, -a - 1)], color="muted", width=0.3,
                      fill="ink" if v < 0 else "white")
    c.segment((8, 0.5), (8, -16.5), color="accent", width=1.2)
    c.segment((-0.5, -8), (16.5, -8), color="accent", width=1.2)
    for i in (0, 5, 10, 15):
        c.label((-0.3, -i - 0.5), str(i), pos="left", size="scriptsize", gap=1)
        c.label((i + 0.5, 0.3), str(i), pos="above", size="scriptsize", gap=1)
    c.label((-2.2, -8), "a", pos="left", size="small", gap=0)
    c.label((8, 1.9), "x", pos="above", size="small", gap=0)
