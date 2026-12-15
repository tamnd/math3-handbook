"""F1, Chapter 9, fig:crt-grid. The numbers 0 to 14 in a grid by their remainders modulo 3 and modulo 5.

The number n sits in the column n mod 5 and the row n mod 3. Each of the 15 cells gets exactly one number, which is
the Chinese remainder theorem for 3 and 5. The walk 0, 1, 2, ... moves one step right and one step down each time,
wrapping round at the edges. The cell of 8, the solution of x = 2 mod 3 and x = 3 mod 5, is in the accent. The
method: the program places the numbers and checks that no cell is used twice.
"""

from mhb.figlib import figure

M, N = 3, 5
CELLS = {}
for n in range(M * N):
    key = (n % N, n % M)
    assert key not in CELLS
    CELLS[key] = n
assert len(CELLS) == 15 and CELLS[(3, 2)] == 8

ALT = ("A grid with 3 rows, labelled 0, 1, 2 for the remainder mod 3, and 5 columns, labelled 0 to 4 for the "
       "remainder mod 5. The cells hold the numbers 0 to 14, each once: row 0 reads 0, 6, 12, 3, 9; row 1 reads 10, "
       "1, 7, 13, 4; row 2 reads 5, 11, 2, 8, 14. The cell of 8, in row 2 and column 3, is in colour, and grey arrows "
       "join 0 to 1 and 1 to 2 diagonally.")


def xy(col, row):
    return (col, -row)


@figure("f1-crt-grid", size=(3.0, 2.0), alt=ALT)
def grid(c):
    for (col, row), n in CELLS.items():
        x, y = xy(col, row)
        if n == 8:
            c.polygon([(x - 0.5, y - 0.5), (x + 0.5, y - 0.5), (x + 0.5, y + 0.5), (x - 0.5, y + 0.5)],
                      fill="accent!25", color=None)
        c.label((x, y), str(n), pos="center", size="footnotesize", color="accent" if n == 8 else "ink")
    for k in range(M + 1):
        c.path([(-0.5, 0.5 - k), (N - 0.5, 0.5 - k)], color="light", width=0.5)
    for k in range(N + 1):
        c.path([(k - 0.5, 0.5), (k - 0.5, -M + 0.5)], color="light", width=0.5)
    for n in range(2):
        p, q = xy(n % N, n % M), xy((n + 1) % N, (n + 1) % M)
        c.arrow((p[0] + 0.2, p[1] - 0.15), (q[0] - 0.2, q[1] + 0.15), color="muted", width=0.5)
    for col in range(N):
        c.label((col, 0.85), str(col), pos="center", size="scriptsize", color="muted")
    for row in range(M):
        c.label((-0.9, -row), str(row), pos="center", size="scriptsize", color="muted")
    c.text((2, 1.35), r"$n \bmod 5$", size="scriptsize", color="muted")
    c.text((-1.55, -1), r"$n \bmod 3$", size="scriptsize", color="muted")
