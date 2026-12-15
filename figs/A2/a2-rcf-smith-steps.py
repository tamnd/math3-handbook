"""A2, Chapter 7, fig:rcf-smith-steps. The degrees of the entries of M = [[x^2, x + 1], [x - 1, x^2]] through the
Smith algorithm of ex:rcf-smith-two.

Six 2 x 2 grids of degrees, joined by arrows that name the step. A dash is a zero entry, and the pivot at (1, 1) is
framed. The method: the program does the steps on polynomials with integer coefficients (lists, lowest degree first),
reads off the degrees, and checks the end, diag(1, x^4 - x^2 + 1).
"""

from mhb.figlib import FULL, figure


def trim(p):
    p = list(p)
    while p and p[-1] == 0:
        p.pop()
    return p


def add(p, q):
    n = max(len(p), len(q))
    return trim([(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(n)])


def mul(p, q):
    if not p or not q:
        return []
    r = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return trim(r)


def neg(p):
    return [-a for a in p]


def deg(p):
    return len(p) - 1 if p else None


X2, XP1, XM1 = [0, 0, 1], [1, 1], [-1, 1]
M = [[X2, XP1], [XM1, X2]]
stages = [M]
M = [[M[0][1], M[0][0]], [M[1][1], M[1][0]]]                                   # exchange the columns
stages.append(M)
M = [M[0], [add(M[1][j], neg(mul(XM1, M[0][j]))) for j in range(2)]]         # row 2 - (x - 1) row 1
stages.append(M)
M = [[r[0], add(r[1], neg(mul(XM1, r[0])))] for r in M]                      # column 2 - (x - 1) column 1
stages.append(M)
M = [M[1], M[0]]                                                              # exchange the rows
stages.append(M)
f = M[1][0]
M = [M[0], [add(M[1][j], neg(mul(f, M[0][j]))) for j in range(2)]]           # row 2 - (x + 1) row 1
M = [[r[0], add(r[1], neg(mul(r[0], M[0][1])))] for r in M]                  # clear row 1
stages.append(M)
assert M == [[[1], []], [[], [1, 0, -1, 0, 1]]]                               # diag(1, x^4 - x^2 + 1)
DEG = [[[deg(e) for e in row] for row in s] for s in stages]
assert DEG[0] == [[2, 1], [1, 2]] and DEG[2] == [[1, 2], [0, 3]] and DEG[3] == [[1, 0], [0, 3]]
assert DEG[4] == [[0, 3], [1, 0]] and DEG[5] == [[0, None], [None, 4]]
STEPS = [r"\text{cols}", r"R_2 - (x{-}1)R_1", r"C_2 - (x{-}1)C_1", r"\text{rows}", r"\text{clear}"]

ALT = ("Six small 2 by 2 grids of degrees in a row, joined by arrows. The grids read: 2, 1, 1, 2; then 1, 2, 2, 1; "
       "then 1, 2, 0, 3; then 1, 0, 0, 3; then 0, 3, 1, 0; then 0, dash, dash, 4. The top left cell is framed in each "
       "grid after the first. The arrows say: exchange columns, row 2 minus x minus 1 times row 1, column 2 minus x "
       "minus 1 times column 1, exchange rows, clear.")

S = 0.36
GAP = 0.8


@figure("a2-rcf-smith-steps", size=(FULL, 1.5), alt=ALT)
def smith_steps(c):
    for k, d in enumerate(DEG):
        x0 = k * (2 * S + GAP)
        c.polygon([(x0, 0), (x0 + 2 * S, 0), (x0 + 2 * S, -2 * S), (x0, -2 * S)], color="muted", width=0.4)
        if k > 0:
            c.region([(x0, 0), (x0 + S, 0), (x0 + S, -S), (x0, -S)], color="accent", edge="accent")
        for i in range(2):
            for j in range(2):
                e = d[i][j]
                c.label((x0 + (j + 0.5) * S, -(i + 0.5) * S), "-" if e is None else str(e), pos="center",
                        size="footnotesize", color="muted" if e is None else "ink")
        if k < len(STEPS):
            a, b = x0 + 2 * S + 0.06, x0 + 2 * S + GAP - 0.06
            c.arrow((a, -S), (b, -S), color="muted")
            up = k % 2 == 0
            c.label(((a + b) / 2, 0 if up else -2 * S), STEPS[k], pos="above" if up else "below", size="scriptsize",
                    color="muted", gap=3)
