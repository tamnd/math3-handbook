"""A20, Chapter 7, fig:wkch-table. The root multiplicities of the matrix (2, -3; -3, 2) at the degrees (a, b) with
a + b <= 14, from the denominator identity by the recursion of Section 7.5: the coefficient of e^(-beta) in the
product of the factors of the roots of smaller height, minus the coefficient in the sum over W. Checked: the values
agree with the table of examples/A20/character, they are symmetric in (a, b), the real roots (1, 0), (1, 3), (8, 3)
and their mirrors have multiplicity 1, and every root of height >= 2 lies between the two lines where the squared
length a^2 + b^2 - 3ab is 0, or is real."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure  # noqa: E402

A = ((2, -3), (-3, 2))
H = 14


def mul(p, q):
    r = {}
    for (a, b), x in p.items():
        for (c, d), y in q.items():
            if a + b + c + d <= H:
                r[a + c, b + d] = r.get((a + c, b + d), 0) + x * y
    return {k: v for k, v in r.items() if v}


# The sum side: rho - w(rho) by words, as in fig:wkch-opening.
S = {(0, 0): 1}
frontier = [((0, 0), 1)]
while frontier:
    nxt = []
    for x, s in frontier:
        for i in range(2):
            y = list(x)
            y[i] = x[i] - (x[0] * A[i][0] + x[1] * A[i][1]) + 1
            y = tuple(y)
            if sum(y) > sum(x) and sum(y) <= H and y not in S:
                S[y] = -s
                nxt.append((y, -s))
    frontier = nxt
assert S == {(0, 0): 1, (1, 0): -1, (0, 1): -1, (4, 1): 1, (1, 4): 1}

mult = {}
R = {(0, 0): 1}
for h in range(1, H + 1):
    new = {}
    for a in range(h + 1):
        beta = (a, h - a)
        m = R.get(beta, 0) - S.get(beta, 0)
        assert m >= 0
        if m:
            new[beta] = m
    for beta, m in new.items():
        for _ in range(m):
            R = mul(R, {(0, 0): 1, beta: -1})
    mult.update(new)

TABLE = {1: [1, 1, 1, 0], 2: [1, 2, 1, 1], 3: [3, 4, 4, 3, 2, 1], 4: [6, 9, 9, 9, 6, 4, 1],
         5: [16, 23, 27, 27, 23], 6: [39, 60, 73], 7: [107]}
for a, row in TABLE.items():
    for k, m in enumerate(row):
        assert mult.get((a, a + k), 0) == m, (a, k, m, mult.get((a, a + k)))
assert all(mult.get((b, a), 0) == m for (a, b), m in mult.items())
REAL = {(1, 0), (0, 1), (1, 3), (3, 1), (3, 8), (8, 3)}
assert all(mult[r] == 1 for r in REAL)
for (a, b), m in mult.items():
    assert (a, b) in REAL or a * a + b * b - 3 * a * b <= 0

ALT = ("A grid of degrees (a, b) with a + b at most 14. At each root a number gives its multiplicity. The numbers are "
       "symmetric in the diagonal and grow along it: 1, 1, 3, 6, 16, 39, 107. They fill a wedge around the diagonal "
       "between the slopes 0.38 and 2.62. The real roots (1, 0), (0, 1), (1, 3), "
       "(3, 1), (3, 8) and (8, 3) are marked in colour.")


@figure("a20-wkch-table", size=(FULL, 3.6), panels=1, aspect="equal", alt=ALT)
def draw(c):
    c.view(-0.8, 11.4, -0.8, 11.4)
    c.grid(0, 11, 0, 11, step=1.0)
    for (a, b), m in sorted(mult.items()):
        if a > 11 or b > 11:
            continue
        col = "accent" if (a, b) in REAL else "ink"
        c.label((a, b), str(m), pos="center", size="scriptsize", color=col, math=False, halo=True)
    c.label((11.1, -0.5), "a", pos="center", size="scriptsize", color="muted")
    c.label((-0.5, 11.1), "b", pos="center", size="scriptsize", color="muted")
