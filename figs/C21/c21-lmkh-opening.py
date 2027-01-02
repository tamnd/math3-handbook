"""C21, Chapter 4, fig:lmkh-opening. The pairs of supports of equal size of the 3 x 3 game eq:lmkh-opening-game.

For each pair (I, J) of sets of rows and columns with |I| = |J|, the program solves in exact arithmetic the
equations of the support condition: y has the support J and makes the rows of I give equal payoffs, and x has the
support I and makes the columns of J give equal payoffs. The pair carries an equilibrium if the solutions exist,
are positive on I and J, and no row outside I and no column outside J does better. The program checks that exactly
three of the 19 pairs carry an equilibrium, the three of sec:lmkh-opening: row 2 with column 3, the supports {1, 3}
and {1, 2} with y = (2/5, 3/5, 0), and the full supports with x = (1/3, 1/3, 1/3) and y = (1/4, 1/2, 1/4).
"""

from fractions import Fraction as F
from itertools import combinations

from mhb.figlib import FULL, figure

A = [[3, 2, 3], [2, 2, 4], [0, 4, 2]]
B = [[3, 4, 1], [3, 3, 4], [3, 2, 4]]
R = range(3)


def solve(rows, rhs):
    """The solution of the square system rows z = rhs, or None if the system is singular."""
    n = len(rows)
    a = [[F(x) for x in r] + [F(b)] for r, b in zip(rows, rhs)]
    for c in range(n):
        piv = next((r for r in range(c, n) if a[r][c] != 0), None)
        if piv is None:
            return None
        a[c], a[piv] = a[piv], a[c]
        for r in range(n):
            if r != c and a[r][c] != 0:
                f = a[r][c] / a[c][c]
                a[r] = [x - f * y for x, y in zip(a[r], a[c])]
    return [a[r][n] / a[r][r] for r in range(n)]


def mix(M, own, other):
    """The mixed strategy on `other` (columns of M) that equalizes the rows `own` of M, or None."""
    k = len(own)
    rows = [[M[i][j] for j in other] + [-1] for i in own] + [[1] * k + [0]]
    z = solve(rows, [0] * k + [1])
    if z is None or any(t <= 0 for t in z[:k]):
        return None
    s = [F(0)] * 3
    for j, t in zip(other, z[:k]):
        s[j] = t
    return s


def equilibrium(I, J):
    y = mix(A, I, J)
    x = mix([[B[i][j] for i in R] for j in R], J, I)
    if x is None or y is None:
        return None
    ay = [sum(A[i][j] * y[j] for j in R) for i in R]
    bx = [sum(B[i][j] * x[i] for i in R) for j in R]
    if max(ay) == ay[I[0]] and max(bx) == bx[J[0]]:
        return x, y
    return None


SETS = {k: list(combinations(R, k)) for k in (1, 2, 3)}
EQ = {(I, J): equilibrium(I, J) for k in SETS for I in SETS[k] for J in SETS[k]}
assert len(EQ) == 19
FOUND = {key: e for key, e in EQ.items() if e}
assert set(FOUND) == {((1,), (2,)), ((0, 2), (0, 1)), ((0, 1, 2), (0, 1, 2))}
assert FOUND[(0, 2), (0, 1)][1] == [F(2, 5), F(3, 5), 0]
assert FOUND[(0, 1, 2), (0, 1, 2)] == ([F(1, 3)] * 3, [F(1, 4), F(1, 2), F(1, 4)])


def name(s):
    return r"\{" + ", ".join(str(i + 1) for i in s) + r"\}"


ALT = ("Three panels of square cells. Each panel lists the supports I of the row player down the left side and "
       "the supports J of the column player across the top. The first panel is a 3 by 3 grid for the supports of "
       "size 1, the second a 3 by 3 grid for the supports of size 2, and the third a single cell for the full "
       "supports. Three cells are filled: row {2} with column {3} in the first panel, row {1, 3} with column "
       "{1, 2} in the second, and the single cell of the third.")


@figure("c21-lmkh-opening", size=(FULL, 1.9), panels=3, alt=ALT)
def opening(*panels):
    for p, k in zip(panels, (1, 2, 3)):
        p.view(-1.6, 3.1, -0.2, 4.0)
        p.caption = rf"$|I| = |J| = {k}$"
        n = len(SETS[k])
        x0 = (3 - n) / 2
        for r, I in enumerate(SETS[k]):
            for c, J in enumerate(SETS[k]):
                x, y = x0 + c, 3 - (3 - n) / 2 - r - 1
                box = [(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)]
                if EQ[I, J]:
                    p.region(box, color="accent")
                p.polygon(box, color="ink", width=0.5)
        for r, I in enumerate(SETS[k]):
            p.label((x0, 3 - (3 - n) / 2 - r - 0.5), name(I), pos="left", gap=2.0, size="footnotesize")
        for c, J in enumerate(SETS[k]):
            p.label((x0 + c + 0.5, 3 - (3 - n) / 2), name(J), pos="above", gap=2.0, size="footnotesize")
