"""N1, Chapter 4, fig:ser-cauchy-grid. The products a_i b_j in a grid, collected along the diagonals i + j = n.

The point (i, j) stands for the product a_i b_j. The term c_n of the Cauchy product is the sum along the diagonal
i + j = n; the diagonals for n = 0 to 4 are drawn and labelled. The program checks that the diagonal n holds n + 1
points of the grid, so that the diagonals up to n hold (n + 1)(n + 2)/2 products.
"""

from mhb.figlib import HALF, figure, style

N = 4
diag = {n: [(i, n - i) for i in range(n + 1)] for n in range(N + 1)}
assert all(len(diag[n]) == n + 1 for n in diag) and sum(len(d) for d in diag.values()) == (N + 1) * (N + 2) // 2


@figure("n1-cauchy-product-grid", size=(HALF, 2.4), alt="A square grid of dots, five by five. The columns have the labels a_0 to a_4 from left to right, the rows b_0 to b_4 from bottom to top. The falling anti-diagonals are drawn through the dots and labelled c_1 to c_4, and c_0 is the single dot at the lower left corner. The dots beyond the last diagonal are grey.")
def cauchy_grid(c):
    for n in range(N + 1):
        c.segment((n, 0), (0, n), color="accent", width=style.VECTOR)
        c.label((n + 0.05, -0.05), rf"c_{n}", pos="below right", color="accent", size="footnotesize")
    for i in range(N + 1):
        for j in range(N + 1):
            c.point((i, j), color="ink" if i + j <= N else "muted", r=1.6)
    for i in range(N + 1):
        c.label((i, N + 0.15), rf"a_{i}", pos="above", size="footnotesize")
        c.label((-0.15, i), rf"b_{i}", pos="left", size="footnotesize")
