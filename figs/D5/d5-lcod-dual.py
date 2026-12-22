"""D5, Chapter 2, fig:lcod-dual. The generator matrix of the [8,4,4] code, and its products with itself.

The rows of G = [I | A] are 10000111, 01001011, 00101101 and 00011110. The picture shows G, its transpose and the
4 x 4 matrix G G^T over F_2, which is zero. The program checks that all rows are orthogonal to each other and to
themselves, that the code has 16 words with the weights 0 (once), 4 (14 times) and 8 (once), and that exactly 16 of
the 256 words of length 8 are orthogonal to all rows. So the code is its own dual.
"""

from collections import Counter
from itertools import product

from mhb.figlib import FULL, figure, tint

G = ["10000111", "01001011", "00101101", "00011110"]


def dot(x, y):
    return sum(int(a) * int(b) for a, b in zip(x, y)) % 2


def encode(m):
    return "".join(str(sum(a * int(r[j]) for a, r in zip(m, G)) % 2) for j in range(8))


assert all(dot(r, s) == 0 for r in G for s in G)
WORDS = {encode(m) for m in product((0, 1), repeat=4)}
assert Counter(w.count("1") for w in WORDS) == {0: 1, 4: 14, 8: 1}
DUAL = {"".join(w) for w in product("01", repeat=8) if all(dot(w, r) == 0 for r in G)}
assert DUAL == WORDS

ALT = ("Three grids of bits. The first is the matrix G with 4 rows and 8 columns, whose left half is the identity "
       "matrix. The second is its transpose, with 8 rows and 4 columns. After an equals sign comes a 4 by 4 grid of "
       "zeros. Row 1 of G and column 2 of the transpose are tinted, and so is the zero in row 1 and column 2 of the "
       "product.")


@figure("d5-lcod-dual", size=(FULL, 2.5), alt=ALT)
def dual(c):
    def grid(x0, top, rows, on):
        for i, r in enumerate(rows):
            for j, b in enumerate(r):
                x, y = x0 + j, top - i - 1
                c.polygon([(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)], color="muted", width=0.4,
                          fill=tint("accent", 0.75) if on(i, j) else "white")
                c.label((x + 0.5, y + 0.5), str(b), pos="center", size="footnotesize", gap=0)

    grid(0, 2, G, lambda i, j: i == 0)
    c.segment((4, 2.25), (4, -2.25), color="ink", width=1.0)
    grid(9.3, 4, ["".join(r[j] for r in G) for j in range(8)], lambda i, j: j == 1)
    grid(15.2, 2, [[dot(r, s) for s in G] for r in G], lambda i, j: (i, j) == (0, 1))
    c.label((8.65, 0), r"\cdot", pos="center")
    c.label((14.25, 0), "=", pos="center")
    c.label((4, -2.3), "G", pos="below", size="footnotesize")
    c.label((11.3, -4.1), r"G^{\mathsf T}", pos="below", size="footnotesize")
    c.label((17.2, -2.3), r"G G^{\mathsf T}", pos="below", size="footnotesize")
