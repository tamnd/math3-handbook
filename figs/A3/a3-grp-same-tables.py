"""A3, Chapter 1, fig:grp-same-tables. The tables of Z/4 under addition and of U(5) under multiplication.

The group Z/4 is listed as 0, 1, 2, 3 and U(5) as 1, 2, 4, 3, the powers 2^0, 2^1, 2^2, 2^3 mod 5. With this order the
renaming k -> 2^k mod 5 turns the first table into the second, and the two tables show the same pattern of colours.
The program builds both tables, checks that the renaming carries each sum to the product, and colours a cell of either
table by the exponent k of its entry.
"""

from mhb.figlib import FULL, figure, tint

N = 4
A = list(range(N))
M = [pow(2, k, 5) for k in range(N)]
assert M == [1, 2, 4, 3]
REN = dict(zip(A, M))
ADD = [[(a + b) % N for b in A] for a in A]
MUL = [[a * b % 5 for b in M] for a in M]
assert all(REN[ADD[i][j]] == MUL[i][j] for i in range(N) for j in range(N))
EXP = {m: k for k, m in enumerate(M)}
COL = [tint("series1", 0.55), tint("series1", 0.82), tint("series2", 0.55), tint("series2", 0.82)]

ALT = ("Two four by four tables side by side. The left one is addition mod 4 with headings 0, 1, 2, 3. The right "
       "one is multiplication mod 5 with headings 1, 2, 4, 3. Cells are coloured by the position of their entry in "
       "the heading, and the two tables show the same colour pattern.")


def table(c, heads, vals, op, colour_of):
    for i in range(N):
        y = N - 1 - i
        c.label((-0.55, y + 0.5), str(heads[i]), pos="center", size="footnotesize")
        c.label((i + 0.5, N + 0.45), str(heads[i]), pos="center", size="footnotesize")
        for j in range(N):
            v = vals[i][j]
            c.path([(j, y), (j + 1, y), (j + 1, y + 1), (j, y + 1)], closed=True, color="white", width=0.6,
                   fill=COL[colour_of(v)])
            c.label((j + 0.5, y + 0.5), str(v), pos="center", size="footnotesize")
    c.label((-0.55, N + 0.45), op, pos="center", size="footnotesize")


@figure("a3-grp-same-tables", size=(FULL, 2.0), panels=2, alt=ALT)
def same(a, m):
    table(a, A, ADD, "+", lambda v: v)
    a.caption = r"$\mathbb{Z}/4$"
    table(m, M, MUL, r"\cdot", lambda v: EXP[v])
    m.caption = r"$U(5)$"
