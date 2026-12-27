"""N24, Chapter 10, fig:tplz-matrix. A Toeplitz matrix a_{j-k} and a Hankel matrix a_{j+k+1}, both of size 5.

The color of a cell depends only on the index of the coefficient, and it is the same in both matrices. The program
checks that the two matrices are constant on the lines j - k = constant and j + k = constant.
"""

from mhb.figlib import FULL, figure, tint

N = 5
TOEPLITZ = [[j - k for k in range(N)] for j in range(N)]
HANKEL = [[j + k + 1 for k in range(N)] for j in range(N)]
for _j in range(N - 1):
    for _k in range(N - 1):
        assert TOEPLITZ[_j][_k] == TOEPLITZ[_j + 1][_k + 1]
        assert HANKEL[_j][_k + 1] == HANKEL[_j + 1][_k]
assert min(map(min, HANKEL)) == 1 and max(map(max, HANKEL)) == 2 * N - 1


def shade(i):
    if i == 0:
        return tint("muted", 0.62)
    return tint("series1" if i > 0 else "series2", 0.36 + 0.045 * abs(i))


ALT = ("Two squares with 5 by 5 cells. Left: the entries a_0 stand on the diagonal, a_1 to a_4 below it in shades of "
       "blue, and a_-1 to a_-4 above it in shades of brown. Each index fills a parallel to the diagonal. Right: the "
       "entry in the upper left corner is a_1, and the indices increase to a_9 in the lower right corner. Each index "
       "fills a line from the lower left to the upper right, in shades of blue that become lighter.")


@figure("n24-tplz-matrix", size=(FULL * 0.85, 2.3), panels=2, alt=ALT)
def matrix(a, b):
    for c, m, name in ((a, TOEPLITZ, "(a_{j-k})"), (b, HANKEL, "(a_{j+k+1})")):
        for j in range(N):
            for k in range(N):
                x, y, i = k, N - 1 - j, m[j][k]
                c.polygon([(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)], fill=shade(i), color="white", width=0.6)
                c.label((x + 0.5, y + 0.5), f"a_{{{i}}}", pos="center", size="scriptsize")
        c.label((N / 2, 0), name, pos="below", size="footnotesize", gap=5)
