"""A20, Chapter 7, fig:wkch-principal. The weight multiplicities of the basic module L(Lambda_0) of affine sl_2 at
the degrees (a, b), weight Lambda_0 - a alpha_0 - b alpha_1, for a + b <= 8, and the sums along the diagonals
a + b = k. The character is computed here from the Weyl-Kac formula: the alternating sum over the orbit of
Lambda_0 + rho, divided by the same sum for rho (the denominator identity). Checked: the multiplicities agree with
the program examples/A20/character, and the diagonal sums are the numbers of partitions of k into odd parts, the
coefficients of the product 1 / prod (1 - q^(2n - 1)) of Section 7.8."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure  # noqa: E402

A = ((2, -2), (-2, 2))
H = 14


def orbit_sum(m):
    """The sum of eps(w) e^{-(a, b)} over w(Lambda + rho) = Lambda + rho - (a, b), with <Lambda + rho, alpha_i^v> = m_i."""
    s = {(0, 0): 1}
    frontier = [((0, 0), 1)]
    while frontier:
        nxt = []
        for x, e in frontier:
            for i in range(2):
                y = list(x)
                y[i] = x[i] + m[i] - (A[i][0] * x[0] + A[i][1] * x[1])
                y = tuple(y)
                if sum(y) > sum(x) and sum(y) <= H and y not in s:
                    s[y] = -e
                    nxt.append((y, -e))
        frontier = nxt
    return s


NUM = orbit_sum((2, 1))
DEN = orbit_sum((1, 1))
assert NUM == {(0, 0): 1, (2, 0): -1, (0, 1): -1, (4, 1): 1, (2, 5): 1, (4, 8): -1}
assert DEN == {(0, 0): 1, (1, 0): -1, (0, 1): -1, (3, 1): 1, (1, 3): 1, (6, 3): -1, (3, 6): -1}

# Divide NUM by DEN: CH * DEN = NUM, with DEN(0, 0) = 1, by induction on the height.
CH = {}
for h in range(H + 1):
    for a in range(h + 1):
        b = h - a
        c = NUM.get((a, b), 0)
        for (p, q), d in DEN.items():
            if (p, q) != (0, 0) and p <= a and q <= b:
                c -= d * CH.get((a - p, b - q), 0)
        CH[a, b] = c
assert all(c >= 0 for c in CH.values())
assert max(b for (a, b), m in CH.items() if m and a + b <= 8) == 4

GRID = [[1, 0, 0, 0, 0, 0, 0], [1, 1, 1, 0, 0, 0, 0], [0, 1, 2, 1, 0, 0, 0], [0, 0, 2, 3, 2, 0, 0],
        [0, 0, 1, 3, 5, 3, 1], [0, 0, 0, 1, 5, 7, 5], [0, 0, 0, 0, 2, 7, 11]]
for a, row in enumerate(GRID):
    for b, c in enumerate(row):
        assert CH[a, b] == c, (a, b, CH[a, b], c)

ODD = [1, 1, 1, 2, 2, 3, 4, 5, 6, 8, 10, 12, 15, 18, 22]
p = [1] + [0] * H
for part in range(1, H + 1, 2):
    for k in range(part, H + 1):
        p[k] += p[k - part]
assert p == ODD
SUMS = [sum(CH[a, k - a] for a in range(k + 1)) for k in range(H + 1)]
assert SUMS == ODD, SUMS

K = 8
ALT = ("Numbers at the points (a, b) with a + b at most 8: the dimensions of the weight spaces of the basic module of "
       "affine sl2. Thin lines separate the diagonals a + b = k. Below each diagonal its sum is written: 1, 1, 1, 2, "
       "2, 3, 4, 5, 6 for k = 0 to 8. These are the numbers of partitions of k into odd parts.")


@figure("a20-wkch-principal", size=(FULL, 3.4), panels=1, aspect="equal", alt=ALT)
def draw(c):
    c.view(-0.9, K + 1.9, -1.9, 5.9)
    for k in range(K):
        top = min(k + 1.0, 4.8)
        c.segment((k + 1, -0.5), (k + 0.5 - top, top), color="muted", width=0.3)
    for (a, b), m in sorted(CH.items()):
        if a + b <= K and m:
            c.label((a, b), str(m), pos="center", size="scriptsize", math=False, halo=True)
    for k in range(K + 1):
        c.label((k + 1.15, -1.15), str(SUMS[k]), pos="center", size="scriptsize", color="accent", math=False)
    c.label((K + 1.5, 0.0), "a", pos="center", size="scriptsize", color="muted")
    c.label((-0.6, 5.5), "b", pos="center", size="scriptsize", color="muted")
