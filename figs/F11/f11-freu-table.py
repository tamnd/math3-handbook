"""F11, Chapter 10, fig:freu-table. The groups pi_k(S^n) for 1 <= k <= 8 and 1 <= n <= 6.

A grid with a row for each n, from n = 1 at the top to n = 6 at the bottom, and a column for each k, from k = 1 on
the left to k = 8 on the right. Each cell holds the name of pi_k(S^n). The cells with 1 <= k <= 2n - 2 are shaded:
there one step down and to the right, along the stem k - n, gives the same group. The groups are the classical
groups of the spheres as spaces [Toda 1962; HoTT book, Table 8.1], the same data as examples/F11/stable.

The program checks the pattern that the figure shows: at each shaded cell whose neighbour down the stripe is in the
table, the two names agree; there are 19 such cells; and each cell left of the diagonal holds 0.
"""

from mhb.figlib import figure

TABLE = [
    ["Z", "0", "0", "0", "0", "0", "0", "0"],
    ["0", "Z", "Z", "Z/2", "Z/2", "Z/12", "Z/2", "Z/2"],
    ["0", "0", "Z", "Z/2", "Z/2", "Z/12", "Z/2", "Z/2"],
    ["0", "0", "0", "Z", "Z/2", "Z/2", "ZxZ/12", "Z/2^2"],
    ["0", "0", "0", "0", "Z", "Z/2", "Z/2", "Z/24"],
    ["0", "0", "0", "0", "0", "Z", "Z/2", "Z/2"],
]
TEX = {"Z": r"\mathbb{Z}", "0": "0", "Z/2": r"\mathbb{Z}/2", "Z/12": r"\mathbb{Z}/12", "Z/24": r"\mathbb{Z}/24",
       "ZxZ/12": r"\mathbb{Z} \times \mathbb{Z}/12", "Z/2^2": r"(\mathbb{Z}/2)^2"}

WIDTHS = [0.5, 0.5, 0.5, 0.5, 0.5, 0.58, 1.0, 0.7]     # the widths of the columns k = 1, ..., 8
X0 = 0.4                                                     # the left edge of the grid
TOPY, ROWH = 2.55, 0.37                                       # the top of row n = 1, and the height of a row
LEFT = [X0 + sum(WIDTHS[:i]) for i in range(9)]
W, H = LEFT[-1] + 0.05, TOPY + 0.42


def shaded(n, k):
    return 1 <= k <= 2 * n - 2


count = 0
for n in range(1, 7):
    for k in range(1, 9):
        if k < n:
            assert TABLE[n - 1][k - 1] == "0"
        if shaded(n, k) and n < 6 and k < 8:
            count += 1
            assert TABLE[n - 1][k - 1] == TABLE[n][k], (n, k)
assert count == 19

ALT = ("A table of the homotopy groups of spheres: rows n = 1 to 6 from top to bottom, columns k = 1 to 8 from left "
       "to right. The diagonal holds Z, the cells left of it hold 0. The cells with k at most 2n - 2 are shaded. "
       "Row 2 reads 0, Z, Z, Z/2, Z/2, Z/12, Z/2, Z/2; row 3 reads 0, 0, Z, Z/2, Z/2, Z/12, Z/2, Z/2; row 4 reads 0, "
       "0, 0, Z, Z/2, Z/2, Z x Z/12, (Z/2)^2; row 5 ends Z, Z/2, Z/2, Z/24; row 6 ends Z, Z/2, Z/2.")


@figure("f11-freu-table", size=(W, H), alt=ALT)
def table(c):
    c.view(0, W, 0.2, H)
    bottom = TOPY - 6 * ROWH
    for n in range(1, 7):
        y1 = TOPY - (n - 1) * ROWH
        y0 = y1 - ROWH
        for k in range(1, 9):
            x0, x1 = LEFT[k - 1], LEFT[k]
            if shaded(n, k):
                c.region([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="accent")
            c.label(((x0 + x1) / 2, (y0 + y1) / 2), TEX[TABLE[n - 1][k - 1]], pos="center", size="scriptsize")
        c.label((X0 / 2 + 0.04, (y0 + y1) / 2), rf"n = {n}" if n == 1 else str(n), pos="center",
                size="scriptsize")
    for k in range(1, 9):
        c.label(((LEFT[k - 1] + LEFT[k]) / 2, TOPY + 0.2), rf"k = {k}" if k == 1 else str(k), pos="center",
                size="scriptsize")
    for x in LEFT:
        c.path([(x, bottom), (x, TOPY)], color="light", width=0.4)
    for n in range(7):
        y = TOPY - n * ROWH
        c.path([(X0, y), (LEFT[-1], y)], color="light", width=0.4)
