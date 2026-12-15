"""A2, Chapter 1, fig:fld-f5-tables. The addition and the multiplication tables of the field F_5.

Each cell holds a + b or a b reduced mod 5, and its colour is the value. In the multiplication table every row of a
nonzero a holds each of the values 0 to 4 once, so the value 1 appears in it once: that cell gives the inverse of a.
The program checks the tables against the integers mod 5 and checks that each nonzero row is a permutation.
"""

from mhb.figlib import FULL, figure, style, tint

P = 5
ADD = [[(a + b) % P for b in range(P)] for a in range(P)]
MUL = [[(a * b) % P for b in range(P)] for a in range(P)]
for a in range(1, P):
    assert sorted(MUL[a][1:]) == list(range(1, P))
    assert sum(1 for b in range(P) if MUL[a][b] == 1) == 1
INV = {a: next(b for b in range(P) if MUL[a][b] == 1) for a in range(1, P)}
assert INV == {1: 1, 2: 3, 3: 2, 4: 4}
COL = ["series1", "series2", "series3", "series4", "series5"]

ALT = ("Two five by five tables of coloured cells, one for addition and one for multiplication in the field with "
       "five elements. Each cell shows a number from 0 to 4 and its colour stands for that number. In the "
       "multiplication table the cells with the value 1 are circled: one in each nonzero row, at the columns 1, 3, "
       "2 and 4 for the rows 1, 2, 3 and 4.")


def table(c, vals, op, mark_one):
    for a in range(P):
        y = P - 1 - a
        c.label((-0.5, y + 0.5), str(a), pos="center", size="footnotesize")
        for b in range(P):
            v = vals[a][b]
            c.path([(b, y), (b + 1, y), (b + 1, y + 1), (b, y + 1)], closed=True, color="white", width=0.6,
                   fill=tint(COL[v], 0.72))
            c.label((b + 0.5, y + 0.5), str(v), pos="center", size="footnotesize")
            if mark_one and v == 1:
                c.circle((b + 0.5, y + 0.5), 0.36, color="ink", width=style.VECTOR)
    for b in range(P):
        c.label((b + 0.5, P + 0.4), str(b), pos="center", size="footnotesize")
    c.label((-0.5, P + 0.4), op, pos="center", size="footnotesize")


@figure("a2-fld-f5-tables", size=(FULL, 2.2), panels=2, alt=ALT)
def f5_tables(a, m):
    table(a, ADD, "+", False)
    a.caption = "addition"
    table(m, MUL, r"\cdot", True)
    m.caption = "multiplication"
