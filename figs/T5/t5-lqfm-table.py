"""T5, Chapter 11, fig:lqfm-table. The Hilbert symbol on the square classes of Q_2, Q_3 and Q_5.

The program does not use the formulas for the symbol. It looks for primitive zeros of z^2 = a x^2 + b y^2 modulo p^3, or
modulo 2^5: such a zero lifts to a zero in Q_p. Then it checks that the tables are symmetric, bimultiplicative and
nondegenerate.
"""

from mhb.figlib import FULL, figure, tint

CLASSES = {2: [1, 3, 5, 7, 2, 6, 10, 14], 3: [1, -1, 3, -3], 5: [1, 2, 5, 10]}


def symbol(p, a, b):
    m = 32 if p == 2 else p ** 3
    squares = {z * z % m for z in range(m)}
    # a primitive zero can be scaled so that one of its unit coordinates is 1: x = 1, y = 1 or z = 1
    if any((a + b * t) % m in squares or (a * t + b) % m in squares for t in squares):
        return 1
    return 1 if any((a * s + b * t - 1) % m == 0 for s in squares for t in squares) else -1


def same(p, a, b):
    """If a and b are in one square class of Q_p."""
    n, k = a * b, 0
    while n % p == 0:
        n, k = n // p, k + 1
    return k % 2 == 0 and (n % 8 == 1 if p == 2 else pow(n, (p - 1) // 2, p) == 1)


TABLES = {p: [[symbol(p, a, b) for b in cl] for a in cl] for p, cl in CLASSES.items()}
for p, cl in CLASSES.items():
    T, n = TABLES[p], len(cl)
    assert all(T[i][j] == T[j][i] for i in range(n) for j in range(n))
    assert all(sum(row) == 0 for row in T[1:]) and set(T[0]) == {1}
    for i, a in enumerate(cl):
        for j, b in enumerate(cl):
            k = next(k for k, d in enumerate(cl) if same(p, a * b, d))
            assert all(T[i][m] * T[j][m] == T[k][m] for m in range(n))
assert [CLASSES[2][j] for j, s in enumerate(TABLES[2][4]) if s < 0] == [3, 5, 6, 10]
assert [a for i, a in enumerate(CLASSES[2]) if TABLES[2][i][i] < 0] == [3, 7, 6, 14]

ALT = ("Three tables of the Hilbert symbol. The table for Q_2 has 8 rows and 8 columns with the classes 1, 3, 5, "
       "7, 2, 6, 10, 14. The tables for Q_3, with 1, -1, 3, -3, and for Q_5, with 1, 2, 5, 10, have 4 rows and 4 "
       "columns. The first row is empty, and in each other row half of the boxes are filled.")


@figure("t5-lqfm-table", size=(FULL, 2.55), alt=ALT)
def plot(c):
    c.view(-1.1, 19.9, -8.2, 1.9)
    for p, x0 in ((2, 0.0), (3, 10.2), (5, 15.9)):
        cl = CLASSES[p]
        n = len(cl)
        c.label((x0 + n / 2, 1.5), rf"\mathbb{{Q}}_{p}", pos="center", size="small", gap=0)
        for i, a in enumerate(cl):
            c.label((x0 + i + 0.5, 0.42), str(a), pos="center", size="scriptsize", gap=0)
            c.label((x0 - 0.5, -i - 0.5), str(a), pos="center", size="scriptsize", gap=0)
            for j in range(n):
                box = [(x0 + j, -i), (x0 + j + 1, -i), (x0 + j + 1, -i - 1), (x0 + j, -i - 1)]
                if TABLES[p][i][j] < 0:
                    c.region(box, color="accent", k=0.4)
        for i in range(n + 1):
            wide = 0.9 if i in (0, n // 2, n) else 0.4
            c.segment((x0 + i, 0), (x0 + i, -n), color="ink" if wide > 0.5 else "muted", width=wide)
            c.segment((x0, -i), (x0 + n, -i), color="ink" if wide > 0.5 else "muted", width=wide)
