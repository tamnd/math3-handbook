"""D2, Chapter 8, fig:lbl-boustrophedon. The boustrophedon triangle for n <= 6.

The method: the program builds T(n, k) with T(0, 0) = 1, T(n, 0) = 0 and T(n, k) = T(n, k - 1) + T(n - 1, n - k),
checks that the last entries T(n, n) are the zigzag numbers 1, 1, 1, 2, 5, 16, 61, and that the sums of the rows are
the next zigzag numbers, and checks them against a brute-force count of the alternating permutations of [n] for
n <= 7. Row n is drawn from left to right when n is even and from right to left when n is odd, so that each entry
sits between the entry before it and the entry above it. The last entry of each row is in the accent colour.
"""

from itertools import permutations

from mhb.figlib import FULL, figure, style

N = 6
T = [[1]]
for n in range(1, N + 2):
    row = [0]
    for k in range(1, n + 1):
        row.append(row[k - 1] + T[n - 1][n - k])
    T.append(row)


def zigzag(n):
    return sum(1 for w in permutations(range(n)) if all((w[i] < w[i + 1]) == (i % 2 == 0) for i in range(n - 1)))


E = [zigzag(n) for n in range(N + 2)]
assert E == [1, 1, 1, 2, 5, 16, 61, 272]
assert [T[n][n] for n in range(N + 2)] == E
assert [sum(T[n]) for n in range(N + 1)] == E[1:]

ALT = ("A triangle of numbers with seven rows. Row 0 is 1. Row 1, read from right to left, is 0, 1. Row 2, from left "
       "to right, is 0, 1, 1. Row 3, from right to left, is 0, 1, 2, 2. Row 4, from left to right, is 0, 2, 4, 5, 5. "
       "Row 5, from right to left, is 0, 5, 10, 14, 16, 16. Row 6, from left to right, is 0, 16, 32, 46, 56, 61, 61. "
       "Small arrows show the direction of each row. The last entry of each row, 1, 1, 1, 2, 5, 16, 61, is coloured.")

DX, DY = 0.95, 0.6


def place(n, k):
    x = (k - n / 2) * DX if n % 2 == 0 else (n / 2 - k) * DX
    return (x, -n * DY)


@figure("d2-lbl-boustrophedon", size=(FULL * 0.85, 2.3), alt=ALT)
def boustrophedon(c):
    for n in range(N + 1):
        for k in range(1, n + 1):
            p, q = place(n, k - 1), place(n, k)
            s = 1 if q[0] > p[0] else -1
            c.arrow((p[0] + s * 0.27, p[1]), (q[0] - s * 0.27, q[1]), color="muted", width=style.CTRL)
        for k in range(n + 1):
            last = k == n
            c.label(place(n, k), str(T[n][k]), pos="center", size="footnotesize",
                    color="accent" if last else "ink")
        c.label((-3.9, -n * DY), f"n = {n}", pos="center", size="scriptsize", color="muted")
