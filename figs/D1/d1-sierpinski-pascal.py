"""D1, Chapter 3, fig:sierpinski-pascal. Rows 0 to 63 of Pascal's triangle modulo 2.

Each entry is a small square in a triangle of rows, dark when the entry is odd and blank when it is even. The method:
the program builds the rows modulo 2 by Pascal's rule, checks each entry against math.comb, checks that row n has
2^s(n) odd entries with s(n) the number of binary digits 1 of n, that row 63 is all odd, that rows 0 to 63 hold
3^6 = 729 odd entries, and that each row 32 + r is row r, then even entries, then row r again.
"""

from math import comb

from mhb.figlib import FULL, figure, tint

N = 64
ROWS = [[1]]
for n in range(1, N):
    p = ROWS[-1]
    ROWS.append([1] + [(p[k - 1] + p[k]) % 2 for k in range(1, n)] + [1])
for n, row in enumerate(ROWS):
    assert row == [comb(n, k) % 2 for k in range(n + 1)]
    assert sum(row) == 2 ** bin(n).count("1")
assert all(ROWS[63]) and sum(map(sum, ROWS)) == 3 ** 6
for r in range(32):
    assert ROWS[32 + r] == ROWS[r] + [0] * (32 - r - 1) + ROWS[r]

ALT = ("A large triangle made of small dark squares, 64 rows high. It is the Sierpinski pattern: three copies of a "
       "triangle of 32 rows, two at the bottom and one on top, around an empty upside-down triangle in the middle, "
       "and each copy is made the same way from three smaller copies, down to single squares.")

S = 0.045


@figure("d1-sierpinski-pascal", size=(FULL * 0.7, 3.1), alt=ALT)
def sierpinski(c):
    for n, row in enumerate(ROWS):
        for k, v in enumerate(row):
            if v:
                x, y = (k - n / 2) * S, -n * S
                c.polygon([(x - S / 2, y - S / 2), (x + S / 2, y - S / 2), (x + S / 2, y + S / 2),
                           (x - S / 2, y + S / 2)], color=None, fill=tint("accent", 0.15))
    for n in (8, 16, 32):
        c.label((-(n / 2) * S - 0.1, -n * S), r"\text{row } %d" % n, pos="left", size="footnotesize",
                color="muted")
