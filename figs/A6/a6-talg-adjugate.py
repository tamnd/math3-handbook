"""A6, Chapter 8, fig:talg-adjugate. A adj(A) = (t^3 + 1) I for a 3 by 3 matrix over Z[t].

Three matrices in a row: A = [[t, 1, 0], [0, t, 1], [1, 0, t]], its adjugate, and the product, drawn with brackets.
Row 1 of A, column 2 of adj(A) and the entry (1, 2) of the product are in the accent colour, and a line below
spells out t(-t) + 1 t^2 + 0 = 0. The program computes the cofactors with polynomials in t (lists of coefficients),
and checks the product and det A = t^3 + 1.
"""

from mhb.figlib import FULL, figure


def padd(p, q):
    n = max(len(p), len(q))
    return [(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(n)]


def pmul(p, q):
    r = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return r


def trim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def det(m):
    if len(m) == 1:
        return m[0][0]
    out = [0]
    for j in range(len(m)):
        minor = [row[:j] + row[j + 1:] for row in m[1:]]
        term = pmul(m[0][j], det(minor))
        out = padd(out, [(-1) ** j * a for a in term])
    return trim(out)


T, ONE, ZERO = [0, 1], [1], [0]
A = [[T, ONE, ZERO], [ZERO, T, ONE], [ONE, ZERO, T]]
COF = [[[(-1) ** (i + j) * a for a in det([r[:j] + r[j + 1:] for k, r in enumerate(A) if k != i])]
        for j in range(3)] for i in range(3)]
ADJ = [[trim(COF[j][i]) for j in range(3)] for i in range(3)]
D = det(A)
assert D == [1, 0, 0, 1]
for i in range(3):
    for j in range(3):
        s = [0]
        for k in range(3):
            s = padd(s, pmul(A[i][k], ADJ[k][j]))
        assert trim(s) == (D if i == j else [0])


def tex(p):
    p = trim(p)
    terms = []
    for e in range(len(p) - 1, -1, -1):
        a = p[e]
        if a == 0:
            continue
        mon = "" if e == 0 else "t" if e == 1 else f"t^{e}"
        coef = str(abs(a)) if (abs(a) != 1 or e == 0) else ""
        terms.append(("-" if a < 0 else "+") + coef + mon)
    if not terms:
        return "0"
    s = "".join(terms)
    return s[1:] if s[0] == "+" else s


ALT = ("Three 3 by 3 matrices in a row: A, with the rows t 1 0, 0 t 1 and 1 0 t; times its adjugate, with the rows "
       "t squared, minus t, 1; then 1, t squared, minus t; then minus t, 1, t squared; equals the matrix with t cubed "
       "plus 1 on the diagonal and 0 elsewhere. Row 1 of A, column 2 of the adjugate and the entry in row 1, column "
       "2 of the product are in the accent colour. Below: t times minus t plus 1 times t squared plus 0 times 1 "
       "equals 0.")

CW, RH = 0.85, 0.55


def matrix(c, x0, m, hot_row=None, hot_col=None, hot_cell=None):
    for i in range(3):
        for j in range(3):
            hot = i == hot_row or j == hot_col or (i, j) == hot_cell
            c.label((x0 + CW * j, -RH * i), m[i][j], pos="center", size="footnotesize",
                    color="accent" if hot else "ink")
    top, bot = 0.35, -RH * 2 - 0.35
    for x, d in ((x0 - 0.45, 0.12), (x0 + CW * 2 + 0.45, -0.12)):
        c.path([(x + d, top), (x, top), (x, bot), (x + d, bot)], width=0.6)


@figure("a6-talg-adjugate", size=(FULL, 1.9), alt=ALT)
def adjugate(c):
    a = [[tex(p) for p in row] for row in A]
    adj = [[tex(p) for p in row] for row in ADJ]
    prod = [[tex(D) if i == j else "0" for j in range(3)] for i in range(3)]
    matrix(c, 0.0, a, hot_row=0)
    c.label((CW * 2 + 0.75, -RH), r"\cdot", pos="center")
    matrix(c, CW * 2 + 1.5, adj, hot_col=1)
    c.label((CW * 4 + 2.25, -RH), "=", pos="center")
    matrix(c, CW * 4 + 3.1, prod, hot_cell=(0, 1))
    c.label((CW * 4 + 2.25, -RH * 2 - 0.9), r"t \cdot (-t) + 1 \cdot t^2 + 0 \cdot 1 = 0", pos="center",
            size="footnotesize", color="accent")
