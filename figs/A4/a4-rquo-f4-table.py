"""A4, Chapter 2, fig:rquo-f4-table. The addition and multiplication tables of F_4 = F_2[x]/(x^2 + x + 1).

The four classes are 0, 1, alpha and alpha + 1, where alpha is the class of x and alpha^2 = alpha + 1. Each cell is
coloured by its entry. The program computes both tables from the rule alpha^2 = alpha + 1, checks that each nonzero row
of the product table holds each nonzero element once (so every nonzero element has an inverse), and checks that alpha
has order 3.
"""

from mhb.figlib import FULL, figure, tint

ELEMS = [(0, 0), (1, 0), (0, 1), (1, 1)]   # (a, b) is a + b alpha
NAMES = ["0", "1", r"\alpha", r"\alpha+1"]


def add(u, v):
    return ((u[0] + v[0]) % 2, (u[1] + v[1]) % 2)


def mul(u, v):
    a, b = u
    c, d = v
    # (a + b alpha)(c + d alpha) = ac + (ad + bc) alpha + bd alpha^2, with alpha^2 = 1 + alpha
    return ((a * c + b * d) % 2, (a * d + b * c + b * d) % 2)


ADD = [[ELEMS.index(add(u, v)) for v in ELEMS] for u in ELEMS]
MUL = [[ELEMS.index(mul(u, v)) for v in ELEMS] for u in ELEMS]
assert all(sorted(MUL[i][1:]) == [1, 2, 3] for i in range(1, 4))
assert MUL[2][2] == 3 and MUL[2][3] == 1          # alpha^2 = alpha + 1, alpha^3 = 1
COL = ["white", tint("series1", 0.75), tint("series2", 0.7), tint("series3", 0.7)]

ALT = ("Two four by four tables with rows and columns headed 0, 1, alpha, alpha plus 1. Left: the addition table, "
       "with 0 on the diagonal. Right: the multiplication table, with a row and a column of zeros, and each other "
       "row holding 1, alpha and alpha plus 1 once each. Each cell is coloured by its entry.")


def grid(c, table, op):
    n = 4
    c.label((-0.55, n + 0.45), op, pos="center", size="footnotesize")
    for i in range(n):
        y = n - 1 - i
        c.label((-0.55, y + 0.5), NAMES[i], pos="center", size="scriptsize")
        c.label((i + 0.5, n + 0.45), NAMES[i], pos="center", size="scriptsize")
        for j in range(n):
            c.path([(j, y), (j + 1, y), (j + 1, y + 1), (j, y + 1)], closed=True, color="muted", width=0.4,
                   fill=COL[table[i][j]])
            c.label((j + 0.5, y + 0.5), NAMES[table[i][j]], pos="center", size="scriptsize")
    c.path([(0, 0), (n, 0), (n, n), (0, n)], closed=True, color="ink", width=0.8)


@figure("a4-rquo-f4-table", size=(FULL, 2.2), panels=2, alt=ALT)
def f4(a, b):
    grid(a, ADD, "+")
    grid(b, MUL, r"\cdot")
