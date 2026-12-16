"""S20, Chapter 9, fig:sqc-times-table (04-sqc-cubes.md).

The table of products i * j for i, j = 1..5 (row i from the top, column j). The L-shape number k holds the places with
max(i, j) = k, with alternating tints. Row headers and column headers 1..5 stand outside. The sum in L-shape k is
k^3, and the sum of the whole table is 15^2 = 225.
"""
from mhb.figlib import FULL, figure

N = 5
L = {k: [(i, j) for i in range(1, N + 1) for j in range(1, N + 1) if max(i, j) == k] for k in range(1, N + 1)}
assert all(sum(i * j for i, j in L[k]) == k ** 3 for k in L)
assert sum(i * j for i in range(1, N + 1) for j in range(1, N + 1)) == 15 ** 2


@figure("s20-sqc-times-table", size=(FULL * 0.45, 2.3), alt="The multiplication table of the numbers 1 to 5, as a square of 25 cells. The cells form five L-shapes in alternating shades: the L-shape number k holds the products in row k and column k up to k. The sums of the L-shapes are 1, 8, 27, 64 and 125.")
def times_table(c):
    for k, cells in L.items():
        for i, j in cells:
            x, y = j - 1, N - i
            c.region([(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)], color="accent",
                     k=0.55 if k % 2 else 0.85, edge="ink", width=0.5)
            c.label((x + 0.5, y + 0.5), str(i * j), pos="center", size="footnotesize")
    for t in range(1, N + 1):
        c.label((t - 0.5, N), str(t), pos="above", size="footnotesize", color="muted")
        c.label((0, N - t + 0.5), str(t), pos="left", size="footnotesize", color="muted")
    c.label((-0.1, N + 0.1), r"\times", pos="above left", size="footnotesize", color="muted")
