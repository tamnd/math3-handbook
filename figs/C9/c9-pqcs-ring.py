"""C9, Chapter 11, fig:pqcs-ring. A product in R_q = Z_q[X]/(X^n + 1) as a matrix times a column, for n = 4.

Column j of the matrix holds the coefficients of X^j a. Multiplying by X moves each coefficient one place down, and
the coefficient that falls off the bottom comes back at the top with a minus sign, since X^4 = -1. The entries above
the diagonal are the wrapped ones and carry the sign. The program asserts, for many random pairs modulo 17, that the
matrix times the column of b gives the coefficients of a b reduced modulo X^4 + 1, and it asserts the example of the
text, (3 + 5X^3)(2X + X^2) = 7 + X + 3X^2 modulo 17.
"""

import random

from mhb.figlib import figure, style, tint

N, Q = 4, 17


def entry(k, j):
    """(index of a, sign) of the entry in row k, column j."""
    return (k - j, 1) if k >= j else (N + k - j, -1)


def matmul(a, b):
    return [sum(entry(k, j)[1] * a[entry(k, j)[0]] * b[j] for j in range(N)) % Q for k in range(N)]


def polymul(a, b):
    full = [0] * (2 * N)
    for i in range(N):
        for j in range(N):
            full[i + j] += a[i] * b[j]
    return [(full[k] - full[k + N]) % Q for k in range(N)]


rng = random.Random(11)
for _ in range(500):
    a = [rng.randrange(Q) for _ in range(N)]
    b = [rng.randrange(Q) for _ in range(N)]
    assert matmul(a, b) == polymul(a, b)
assert polymul([3, 0, 0, 5], [0, 2, 1, 0]) == [7, 1, 3, 0]

ALT = ("A four by four matrix, then a column with b_0 to b_3, an equals sign and a column with c_0 to c_3. Row k and "
       "column j of the matrix hold a with index k minus j on and below the diagonal. Above the diagonal the "
       "entries are shaded and hold minus a with index 4 plus k minus j: minus a_3, minus a_2, minus a_1 in the "
       "first row, minus a_3, minus a_2 in the second and minus a_3 in the third. Each column is the column before "
       "it moved one place down, with the entry from the bottom brought to the top with a minus sign.")

CELL = 1.0


@figure("c9-pqcs-ring", size=(4.6, 2.2), aspect="auto", alt=ALT)
def ring(c):
    c.view(-0.6, 9.6, -0.9, 4.4)
    for k in range(N):
        for j in range(N):
            x0, y0 = j * CELL, (N - 1 - k) * CELL
            idx, sign = entry(k, j)
            c.polygon([(x0, y0), (x0 + CELL, y0), (x0 + CELL, y0 + CELL), (x0, y0 + CELL)],
                      fill=tint("accent", 0.75) if sign < 0 else None, color="ink", width=style.CTRL)
            c.label((x0 + CELL / 2, y0 + CELL / 2), ("-" if sign < 0 else "") + f"a_{idx}", pos="center",
                    size="footnotesize")
    c.label((2.0, -0.1), "\\text{column } j \\text{ holds } X^j a", pos="below", size="scriptsize")
    bx = 4.9
    for k in range(N):
        y0 = (N - 1 - k) * CELL
        c.polygon([(bx, y0), (bx + CELL, y0), (bx + CELL, y0 + CELL), (bx, y0 + CELL)], color="ink",
                  width=style.CTRL)
        c.label((bx + CELL / 2, y0 + CELL / 2), f"b_{k}", pos="center", size="footnotesize")
    c.label((6.8, 2.0), "=", pos="center")
    cx = 7.6
    for k in range(N):
        y0 = (N - 1 - k) * CELL
        c.polygon([(cx, y0), (cx + CELL, y0), (cx + CELL, y0 + CELL), (cx, y0 + CELL)], color="ink",
                  width=style.CTRL)
        c.label((cx + CELL / 2, y0 + CELL / 2), f"c_{k}", pos="center", size="footnotesize")
