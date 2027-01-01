"""G25, Chapter 5, fig:fnpl-matrix. The incidence matrix of the plane of order 3.

The points are the residues modulo 13, and row j is the line D + j for the planar difference set D = {0, 1, 3, 9}.
The program checks that each row and each column has four entries 1 and that any two rows share one column.
"""

from mhb.figlib import FULL, figure

V, D = 13, (0, 1, 3, 9)
ROWS = [{(d + j) % V for d in D} for j in range(V)]
assert all(len(r) == 4 for r in ROWS)
assert all(sum(x in r for r in ROWS) == 4 for x in range(V))
assert all(len(ROWS[i] & ROWS[j]) == 1 for i in range(V) for j in range(i + 1, V))

ALT = ("A square grid of 13 rows and 13 columns. The columns carry the numbers 0 to 12 at the top and the rows the "
       "numbers 0 to 12 at the left. In row j the squares in the columns j, j + 1, j + 3 and j + 9 modulo 13 are "
       "black, and the other squares are white.")


@figure("g25-fnpl-matrix", size=(FULL * 0.6, 3.2), alt=ALT)
def plot(a):
    for i, row in enumerate(ROWS):
        y = V - 1 - i
        for x in range(V):
            sq = [(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)]
            a.polygon(sq, fill="ink" if x in row else "white", color="light", width=0.4)
    for x in range(V):
        a.label((x + 0.5, V), str(x), pos="above", size="footnotesize", gap=2.0)
    for i in range(V):
        a.label((0, V - 0.5 - i), str(i), pos="left", size="footnotesize", gap=2.5)
