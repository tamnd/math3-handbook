"""A8, Chapter 8, fig:symr-row-column. A filling t of (3, 2, 1) and a filling s of (3, 2, 1) as in the row-column
lemma.

The program takes t with the rows 1 2 3, 4 5, 6 and s with the rows 6 4 1, 2 3, 5. It checks that both use each of
1, ..., 6 once, that no two numbers of a row of t lie in one column of s, and that the numbers of row i of t lie in the
columns 1, ..., lambda_i of s, one in each column, as part 2 of the lemma says.
"""

from mhb.figlib import FULL, figure, tint

LAM = (3, 2, 1)
T = [[1, 2, 3], [4, 5], [6]]
S = [[6, 4, 1], [2, 3], [5]]
assert [len(r) for r in T] == list(LAM) == [len(r) for r in S]
assert sorted(sum(T, [])) == list(range(1, 7)) == sorted(sum(S, []))
ROW_OF = {a: i for i, r in enumerate(T) for a in r}
COLS = [[S[i][j] for i in range(len(S)) if j < len(S[i])] for j in range(LAM[0])]
for col in COLS:
    rows = [ROW_OF[a] for a in col]
    assert len(rows) == len(set(rows))
for i, r in enumerate(T):
    assert sorted(j for a in r for j, col in enumerate(COLS) if a in col) == list(range(LAM[i]))

ALT = ("Two Young diagrams of shape (3, 2, 1) side by side. The left one, t, has the rows 1 2 3, 4 5 and 6, and its "
       "rows have three different tints. The right one, s, has the rows 6 4 1, 2 3 and 5, and each box has the tint of "
       "the row of t that holds its number. Each column of s has at most one box of each tint.")
COLORS = ["series1", "series2", "series3"]


def diagram(c, x0, fill_of, rows, name):
    b = 0.8
    for i, r in enumerate(rows):
        for j, a in enumerate(r):
            x, y = x0 + j * b, -i * b
            c.polygon([(x, y), (x + b, y), (x + b, y - b), (x, y - b)], fill=tint(COLORS[fill_of(a)], 0.7),
                      color="ink", width=0.8)
            c.label((x + b / 2, y - b / 2), str(a), pos="center", size="small")
    c.label((x0 + 1.5 * b, 0.45), name, pos="center", size="small")


@figure("a8-symr-row-column", size=(FULL, 1.8), alt=ALT)
def rowcol(c):
    diagram(c, 0.0, lambda a: ROW_OF[a], T, "t")
    diagram(c, 5.0, lambda a: ROW_OF[a], S, "s")
