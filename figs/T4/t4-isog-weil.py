"""T4, Chapter 9, fig:isog-weil.

The Weil pairing e_3 on y^2 = x^3 + 2 over F_7, where E[3] = E(F_7). Rows and columns are P = (0, 3), Q = (3, 1)
and P + Q = (6, 1); the entry in row S and column T is e_3(S, T) in F_7. The values are 1, 4 and 2, the cube roots
of 1 in F_7, with zeta = 4 and zeta^2 = 2. The diagonal is 1 (alternating) and the table turns into its inverse
under transposition.

The method: the program computes Miller's functions f_{3,S} and the pairing e_3(S, T) = -f_{3,S}(T)/f_{3,T}(S),
and checks the table against bilinearity: e_3(aP + bQ, cP + dQ) = 4^(ad - bc).
"""

from mhb.figlib import figure

PR, A = 7, 0
O = None


def add(p, q):
    if p is O:
        return q
    if q is O:
        return p
    if p[0] == q[0] and (p[1] + q[1]) % PR == 0:
        return O
    if p == q:
        m = (3 * p[0] * p[0] + A) * pow(2 * p[1], -1, PR) % PR
    else:
        m = (q[1] - p[1]) * pow(q[0] - p[0], -1, PR) % PR
    x = (m * m - p[0] - q[0]) % PR
    return (x, (m * (p[0] - x) - p[1]) % PR)


def step(r, s, q):
    if r[0] == s[0] and (r[1] + s[1]) % PR == 0:
        return (q[0] - r[0]) % PR
    if r == s:
        m = (3 * r[0] * r[0] + A) * pow(2 * r[1], -1, PR) % PR
    else:
        m = (s[1] - r[1]) * pow(s[0] - r[0], -1, PR) % PR
    t = add(r, s)
    return (q[1] - r[1] - m * (q[0] - r[0])) * pow(q[0] - t[0], -1, PR) % PR


def miller(n, p, q):
    val, r = 1, p
    for _ in range(n - 1):
        val, r = val * step(r, p, q) % PR, add(r, p)
    assert r is O
    return val


def weil(s, t):
    if s == t:
        return 1
    return -miller(3, s, t) * pow(miller(3, t, s), -1, PR) % PR


P, Q = (0, 3), (3, 1)
PQ = add(P, Q)
assert PQ == (6, 1)
ROWS = [P, Q, PQ]
COEF = [(1, 0), (0, 1), (1, 1)]
TABLE = [[weil(s, t) for t in ROWS] for s in ROWS]
assert TABLE == [[1, 4, 4], [2, 1, 2], [2, 4, 1]]
for (a, b), row in zip(COEF, TABLE):
    for (cc, d), val in zip(COEF, row):
        assert val == pow(4, (a * d - b * cc) % 3, PR)
NAME = {1: "1", 4: r"4 = \zeta", 2: r"2 = \zeta^2"}
TINT = {1: None, 4: "series1", 2: "series2"}

ALT = ("A three by three table. The rows and columns are labelled P = (0,3), Q = (3,1) and P + Q = (6,1). Row P "
       "reads 1, 4, 4; row Q reads 2, 1, 2; row P + Q reads 2, 4, 1. Cells with 4 are tinted in one colour and "
       "cells with 2 in another; the diagonal cells hold 1.")


@figure("t4-isog-weil", size=(3.4, 1.9), aspect="equal", alt=ALT)
def table(c):
    c.view(-1.5, 3.25, -0.2, 2.55)
    labels = [r"P", r"Q", r"P + Q"]
    for i in range(3):
        y = 1.6 - 0.7 * i
        c.label((-0.15, y + 0.3), labels[i], pos="left", size="small")
        c.label((0.5 + 0.9 * i, 2.35), labels[i], pos="center", size="small")
        for j in range(3):
            x = 0.9 * j + 0.05
            val = TABLE[i][j]
            if TINT[val]:
                c.region([(x, y), (x + 0.8, y), (x + 0.8, y + 0.6), (x, y + 0.6)], color=TINT[val], k=0.8,
                         edge=TINT[val])
            else:
                c.polygon([(x, y), (x + 0.8, y), (x + 0.8, y + 0.6), (x, y + 0.6)], color="muted", width=0.5)
            c.label((x + 0.4, y + 0.3), NAME[val], pos="center", size="scriptsize")
