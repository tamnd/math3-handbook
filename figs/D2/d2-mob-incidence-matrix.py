"""D2, Chapter 9, fig:mob-incidence-matrix. The zeta function and the Möbius function of the divisors of 12.

The method: with the divisors in the order 1, 2, 3, 4, 6, 12 (a linear extension), zeta(d, e) = 1 when d divides
e. The program inverts zeta by the recursion of eq:mob-inverse, checks that the product of the two matrices is the
identity, and checks that the first row of the inverse is 1, -1, -1, 0, 1, 0, the classical values mu(d).
"""

from mhb.figlib import FULL, figure, style

D = [1, 2, 3, 4, 6, 12]
N = len(D)
ZETA = [[1 if D[j] % D[i] == 0 else 0 for j in range(N)] for i in range(N)]
MU = [[0] * N for _ in range(N)]
for i in range(N):
    MU[i][i] = 1
    for j in range(i + 1, N):
        if ZETA[i][j]:
            MU[i][j] = -sum(MU[i][k] for k in range(i, j) if ZETA[i][k] and ZETA[k][j])
PROD = [[sum(ZETA[i][k] * MU[k][j] for k in range(N)) for j in range(N)] for i in range(N)]
assert PROD == [[int(i == j) for j in range(N)] for i in range(N)]
assert MU[0] == [1, -1, -1, 0, 1, 0]

ALT = ("Two upper triangular 6 by 6 tables side by side, with rows and columns labelled 1, 2, 3, 4, 6, 12. The left "
       "table is the zeta function: a 1 in each place where the row label divides the column label, blank "
       "elsewhere. The right table is its inverse, the Möbius function, with entries 1, minus 1 and 0. Its first "
       "row 1, minus 1, minus 1, 0, 1, 0 is coloured.")

S = 0.42


def table(c, x0, name, M, hot_row):
    c.label((x0 + S * N / 2, S * 1.6), name, pos="center", size="small")
    for k, d in enumerate(D):
        c.label((x0 + S * (k + 0.5), S * 0.55), str(d), pos="center", size="scriptsize", color="muted")
        c.label((x0 - S * 0.5, -S * (k + 0.5)), str(d), pos="center", size="scriptsize", color="muted")
    c.rounded_rect(x0, -S * N, x0 + S * N, 0, 0.04, color="muted", width=style.CTRL)
    for i in range(N):
        for j in range(N):
            if ZETA[i][j]:
                hot = i == hot_row
                if hot:
                    c.rounded_rect(x0 + S * j + 0.04, -S * (i + 1) + 0.04, x0 + S * (j + 1) - 0.04, -S * i - 0.04,
                                   0.04, color="series1", width=style.CTRL, fill="series1!15")
                c.label((x0 + S * (j + 0.5), -S * (i + 0.5)), str(M[i][j]), pos="center", size="footnotesize",
                        color="series1" if hot else "ink")


@figure("d2-mob-incidence-matrix", size=(FULL, 1.95), alt=ALT)
def incidence(c):
    table(c, 0, r"\zeta", ZETA, None)
    table(c, S * N + 1.0, r"\mu", MU, 0)
