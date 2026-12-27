"""D2, Chapter 4, fig:qan-q-pascal. The q-Pascal triangle to row 6.

Each entry is the Gaussian binomial coefficient [n k]_q, written as the string of its coefficients from q^0 up. The
three coloured entries show the rule [5 2] = [4 1] + q^2 [4 2]. The method: the program builds the rows by the first
q-Pascal rule, checks each entry against the quotient of q-factorials, and checks the coloured instance.
"""

from mhb.figlib import FULL, figure


def mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def add(a, b):
    out = [0] * max(len(a), len(b))
    for i, x in enumerate(a):
        out[i] += x
    for i, x in enumerate(b):
        out[i] += x
    return out


def qfact(n):
    f = [1]
    for j in range(1, n + 1):
        f = mul(f, [1] * j)
    return f


def divide(a, b):
    a, q = list(a), [0] * (len(a) - len(b) + 1)
    for i in range(len(q) - 1, -1, -1):
        q[i] = a[i + len(b) - 1] // b[-1]
        for j, y in enumerate(b):
            a[i + j] -= q[i] * y
    assert not any(a)
    return q


ROWS = [[[1]]]
for m in range(1, 7):
    prev = ROWS[-1]
    row = [[1]] + [add(prev[j - 1], [0] * j + prev[j]) for j in range(1, m)] + [[1]]
    ROWS.append(row)
for n, row in enumerate(ROWS):
    for k, g in enumerate(row):
        assert g == divide(qfact(n), mul(qfact(k), qfact(n - k)))
assert ROWS[5][2] == add(ROWS[4][1], [0, 0] + ROWS[4][2])
assert ROWS[6][3] == [1, 1, 2, 3, 3, 3, 3, 2, 1, 1]

ALT = ("A triangle of seven rows. Row n holds the Gaussian binomial coefficients for k from 0 to n, each written as "
       "its string of coefficients. Row 4 reads 1, 1111, 11211, 1111, 1. Row 6 reads 1, 111111, 112232211, "
       "1123333211, 112232211, 111111, 1. The first 1111 and the 11211 of row 4 and the first 1122211 of row 5 are "
       "coloured.")

HOT = {(4, 1), (4, 2), (5, 2)}


@figure("d2-qan-q-pascal", size=(FULL, 2.1), alt=ALT)
def pascal(c):
    for n, row in enumerate(ROWS):
        y = -n * 0.62
        c.label((-8.6, y), rf"n = {n}", pos="right", size="footnotesize", color="muted")
        for k, g in enumerate(row):
            x = (k - n / 2) * 2.2
            s = "".join(map(str, g))
            col = "accent" if (n, k) in HOT else "ink"
            c.text((x, y), s, pos="center", size="footnotesize", color=col)
