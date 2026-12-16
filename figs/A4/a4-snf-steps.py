"""A4, Chapter 9, fig:snf-steps. The run of alg:snf-smith on A = [[4, 6, 2], [6, 4, 8]] in six frames.

The program applies the operations one by one, checks each frame against the one written in the caption of
ex:snf-run, and checks that the last frame is diag(2, 10): the entries have the gcd 2, and the 2 by 2 minors -20, 20
and 40 have the gcd 20 = 2 * 10.
"""

from mhb.figlib import FULL, figure

A = [[4, 6, 2], [6, 4, 8]]


def swap_cols(m, i, j):
    m = [r[:] for r in m]
    for r in m:
        r[i], r[j] = r[j], r[i]
    return m


def add_col(m, j, i, q):
    m = [r[:] for r in m]
    for r in m:
        r[j] += q * r[i]
    return m


F = [A]
F.append(swap_cols(F[-1], 0, 2))
F.append([F[-1][0][:], [x - 4 * y for x, y in zip(F[-1][1], F[-1][0])]])
F.append(add_col(add_col(F[-1], 1, 0, -3), 2, 0, -2))
F.append(add_col(swap_cols(F[-1], 1, 2), 2, 1, -2))
F.append([F[-1][0][:], [-x for x in F[-1][1]]])
assert F == [A, [[2, 6, 4], [8, 4, 6]], [[2, 6, 4], [0, -20, -10]], [[2, 0, 0], [0, -20, -10]],
             [[2, 0, 0], [0, -10, 0]], [[2, 0, 0], [0, 10, 0]]]
MINORS = [A[0][j] * A[1][l] - A[0][l] * A[1][j] for j, l in ((0, 1), (0, 2), (1, 2))]
assert MINORS == [-20, 20, 40] and 2 * 10 == 20

OPS = ["A", r"C_1 \leftrightarrow C_3", r"R_2 - 4R_1", r"C_2 - 3C_1,\ C_3 - 2C_1",
       r"C_2 \leftrightarrow C_3,\ C_3 - 2C_2", r"-R_2"]

ALT = ("Six 2 by 3 matrices in two rows of three, each with the operation that made it written above. A: rows 4, 6, 2 "
       "and 6, 4, 8. Swap columns 1 and 3: rows 2, 6, 4 and 8, 4, 6. Row 2 minus 4 row 1: rows 2, 6, 4 and 0, -20, -10. "
       "Clear row 1: rows 2, 0, 0 and 0, -20, -10. Swap columns 2 and 3 and subtract: rows 2, 0, 0 and 0, -10, 0. "
       "Change the sign of row 2: rows 2, 0, 0 and 0, 10, 0. Entries off the diagonal that are not zero are shaded.")

S = 0.36


def matrix(c, m, x0, y0):
    for i in range(2):
        for j in range(3):
            x, y = x0 + j * S, y0 - (i + 1) * S
            if i != j and m[i][j] != 0:
                c.region([(x, y), (x + S, y), (x + S, y + S), (x, y + S)], color="accent")
            c.path([(x, y), (x + S, y), (x + S, y + S), (x, y + S)], closed=True, color="muted", width=0.4)
            c.label((x + S / 2, y + S / 2), str(m[i][j]), pos="center", size="footnotesize", gap=0)


@figure("a4-snf-steps", size=(FULL, 2.2), alt=ALT)
def steps(c):
    dx, dy = 1.85, 1.3
    for n, m in enumerate(F):
        x0, y0 = (n % 3) * dx, -(n // 3) * dy
        matrix(c, m, x0, y0)
        c.label((x0 + 1.5 * S, y0 + 0.05), OPS[n], pos="above", size="scriptsize")
        if n % 3 < 2:
            c.arrow((x0 + 3 * S + 0.1, y0 - S), (x0 + dx - 0.1, y0 - S), color="muted", width=0.6)
