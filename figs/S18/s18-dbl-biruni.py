"""S18, Chapter 1, fig:dbl-biruni (notes.md).

A chessboard with the squares 2, 3, 5, 9, 17 and 33 marked. Square n holds 2^(n-1) grains, and square 2k-1 holds
the square of the count on square k.
"""
from mhb.figlib import figure

chain = [2, 3, 5, 9, 17, 33]
count = {n: 2 ** (n - 1) for n in chain}
assert all(count[chain[i + 1]] == count[chain[i]] ** 2 for i in range(len(chain) - 1))
assert all(chain[i + 1] == 2 * chain[i] - 1 for i in range(len(chain) - 1))
assert count[33] == 4294967296


def cell(n):
    r, c = divmod(n - 1, 8)
    return c, 7 - r


@figure("s18-dbl-biruni", size=(2.6, 2.6), alt="A chessboard. Six squares are shaded: square 2 with 2 grains, square 3 with 4, square 5 with 16, square 9 with 256, square 17 with 65536 and square 33 with 2 to the power 32. The other squares are white.")
def biruni(c):
    for n in chain:
        x, y = cell(n)
        c.region([(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)], color="accent", k=0.6)
        lab = r"2^{32}" if n == 33 else str(count[n])
        c.label((x + 0.5, y + 0.5), lab, pos="center", size="tiny" if n == 17 else "scriptsize")
    for i in range(9):
        c.segment((i, 0), (i, 8), color="ink", width=0.4)
        c.segment((0, i), (8, i), color="ink", width=0.4)
    c.polygon([(0, 0), (8, 0), (8, 8), (0, 8)], color="ink", width=0.8)
