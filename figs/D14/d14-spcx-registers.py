"""D14, Chapter 3, fig:spcx-registers. The register method for one vertex with two leaves, modulo 5.

The program carries out the four rounds and checks the numbers of the example.
"""

from mhb.figlib import FULL, figure, tint

P, X0, Y0, Z0, BITS = 5, 3, 1, 2, (1, 0)


def f(x, y):
    return (x + y - 2 * x * y) % P


assert [f(a, b) for a in (0, 1) for b in (0, 1)] == [0, 1, 1, 0]
COLUMNS = [(X0, Y0, Z0)]
VALUES = []
for lam in range(1, P):
    x, y, z = COLUMNS[-1]
    x, y = lam * x % P, lam * y % P
    COLUMNS.append((x, y, z))
    x, y = (x + BITS[0]) % P, (y + BITS[1]) % P
    COLUMNS.append((x, y, z))
    VALUES.append(f(x, y))
    z = (z - VALUES[-1]) % P
    COLUMNS.append((x, y, z))
    x, y = (x - BITS[0]) * pow(lam, -1, P) % P, (y - BITS[1]) * pow(lam, -1, P) % P
    COLUMNS.append((x, y, z))
assert VALUES == [2, 1, 3, 3] and [COLUMNS[4 * i][2] for i in range(5)] == [2, 0, 4, 1, 3]
assert all(COLUMNS[4 * i][:2] == (X0, Y0) for i in range(5)) and COLUMNS[-1][2] == (Z0 + f(*BITS)) % P
assert len(COLUMNS) == 17

ALT = ("A table with the three rows X, Y and Z and 17 columns. The first column is 3, 1, 2. Then there are four "
       "rounds for lambda = 1 to 4, each with four columns: times lambda, plus the bits, Z minus f, and back. At the "
       "end of each round X is 3 and Y is 1. The row Z has 2, then 0 after the first round, 4 after the second, 1 "
       "after the third and 3 after the fourth. The cells that were written in the last step are shaded.")


@figure("d14-spcx-registers", size=(FULL, 1.65), aspect="auto", alt=ALT)
def registers(c):
    gap = 0.35

    def left(k):
        return k + gap * ((k + 3) // 4)
    touched = [(), (0, 1), (0, 1), (2,), (0, 1)]
    for k, col in enumerate(COLUMNS):
        x = left(k)
        for row, value in enumerate(col):
            kind = 0 if k == 0 else (k - 1) % 4 + 1
            fill = tint("accent", 0.55 if row == 2 else 0.8) if row in touched[kind] else "white"
            y = 2 - row
            c.polygon([(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)], width=0.5, fill=fill)
            c.label((x + 0.5, y + 0.5), str(value), pos="center", size="footnotesize")
    for row, name in enumerate("XYZ"):
        c.label((-0.15, 2.5 - row), name, pos="left", size="footnotesize")
    for lam in range(1, P):
        a, b = left(4 * lam - 3), left(4 * lam) + 1
        c.brace((a + 0.1, 3.15), (b - 0.1, 3.15), rf"\lambda = {lam}", size="footnotesize")
        for i, words in enumerate((r"\cdot \lambda", "+", "-f", r"\leftarrow")):
            c.label((a + i + 0.5, -0.45), words, pos="center", size="scriptsize")
