"""D11, Chapter 5, fig:php-grid. The 21 by 21 table of girls and boys in IMO 2001, Problem 3.

Row g and column b of the table stand for a girl and a boy, and the cell holds a problem that both solved. In the
proof, if no problem is solved by three girls and three boys, every row has at least 11 cells whose problem is
solved by at least three boys, and every column has at least 11 cells whose problem is solved by at least three
girls; no cell is of both kinds. The figure shows a filling in which every row has 11 cells of the first kind
(shaded), and checks that then every column has only 10 cells left for the second kind. The method: the program
shades the cell (g, b) when (b - g) mod 21 < 11 and counts rows and columns, and checks 21 * 11 + 21 * 11 > 441.
"""

from mhb.figlib import FULL, figure, tint

N, K = 21, 11
SHADE = {(g, b) for g in range(N) for b in range(N) if (b - g) % N < K}
assert all(sum((g, b) in SHADE for b in range(N)) == K for g in range(N))
assert all(N - sum((g, b) in SHADE for g in range(N)) == N - K for b in range(N))
assert N * K + N * K == 462 > N * N == 441

S = 0.1
ALT = ("A square table of 21 rows and 21 columns. In each row, 11 cells in a band that wraps around are shaded, and "
       "10 are white. The top row is outlined: it has 11 shaded cells. The left column is outlined: it has only 10 "
       "white cells, one short of the 11 that the proof needs.")


@figure("d11-php-grid", size=(FULL, 2.6), alt=ALT)
def grid(c):
    for g in range(N):
        for b in range(N):
            x, y = b * S, (N - 1 - g) * S
            c.polygon([(x, y), (x + S, y), (x + S, y + S), (x, y + S)], color=tint("ink", 0.6), width=0.3,
                      fill=tint("accent", 0.55) if (g, b) in SHADE else "white")
    c.polygon([(0, (N - 1) * S), (N * S, (N - 1) * S), (N * S, N * S), (0, N * S)], color="ink", width=1.1)
    c.polygon([(0, 0), (S, 0), (S, N * S), (0, N * S)], color="ink", width=1.1)
    c.label((-0.05, (N - 0.5) * S), r"\text{girl } g", pos="left", size="footnotesize")
    c.label((0.5 * S, N * S + 0.05), r"\text{boy } b", pos="above", size="footnotesize")
    c.text((N * S + 0.25, (N - 0.5) * S), "11 cells: a problem solved by at least 3 boys", pos="right",
           size="footnotesize")
    c.text((N * S + 0.25, (N - 3.5) * S), "each row has at least 11 such cells", pos="right", size="footnotesize")
    c.text((N * S + 0.25, 3.5 * S), "this column has 10 white cells,", pos="right", size="footnotesize")
    c.text((N * S + 0.25, 1.5 * S), "but needs 11 for problems solved by 3 girls", pos="right", size="footnotesize")
