"""P1, Chapter 8, fig:ce-table. A conditional probability mass function as a normalized row of a joint table.

Four fair tosses; X is the number of heads in the first two and Y the number in all four. Panel (a): the joint
probability mass function in units of 1/16, with the marginals of X at the right and of Y at the bottom; the row
X = 1 is shaded. Panel (b): that row divided by p_X(1) = 1/2, the conditional law 1/4, 1/2, 1/4 of Y given X = 1,
with the mean 2. The program builds the table from the 16 outcomes and checks the margins and the row.
"""

from fractions import Fraction
from itertools import product

from mhb.figlib import FULL, figure, style, tint

T = [[0] * 5 for _ in range(3)]
for w in product((0, 1), repeat=4):
    T[w[0] + w[1]][sum(w)] += 1
assert T == [[1, 2, 1, 0, 0], [0, 2, 4, 2, 0], [0, 0, 1, 2, 1]]
ROWS = [sum(r) for r in T]
COLS = [sum(T[i][j] for i in range(3)) for j in range(5)]
assert ROWS == [4, 8, 4] and COLS == [1, 4, 6, 4, 1]
COND = [Fraction(v, ROWS[1]) for v in T[1]]
assert COND[1:4] == [Fraction(1, 4), Fraction(1, 2), Fraction(1, 4)]
assert sum(y * q for y, q in enumerate(COND)) == 2

ALT = ("Two panels. (a) A table with rows x = 0, 1, 2 and columns y = 0 to 4 holding the counts out of 16: "
       "1 2 1 0 0, then 0 2 4 2 0, then 0 0 1 2 1. The row sums 4, 8, 4 are at the right and the column sums 1, 4, 6, "
       "4, 1 at the bottom. The middle row is shaded. (b) Bars at y = 1, 2, 3 with the heights 1/4, 1/2, 1/4, and a "
       "triangle at the mean 2.")


@figure("p1-conditional-table", size=(FULL, 2.2), panels=2, share=False, ratios=(1.5, 1), aspect="auto", alt=ALT)
def table(a, b):
    a.aspect = "equal"
    a.polygon([(0, 1), (5, 1), (5, 2), (0, 2)], fill=tint("accent", 0.8), color=tint("accent", 0.8), width=0.2)
    for i in range(4):
        a.segment((0, i), (6, i), color="muted", width=style.GRID)
    a.segment((0, -1), (5, -1), color="muted", width=style.GRID)
    for j in range(7):
        a.segment((j, -1 if j < 6 else 0), (j, 3), color="muted", width=style.GRID)
    a.segment((5, -1), (5, 3), color="ink", width=style.AXIS)
    a.segment((0, 0), (6, 0), color="ink", width=style.AXIS)
    for i in range(3):
        y = 2.5 - i
        a.label((-0.1, y), f"x = {i}", pos="left", size="footnotesize")
        for j in range(5):
            a.label((j + 0.5, y), str(T[i][j]), pos="center", size="footnotesize")
        a.label((5.5, y), str(ROWS[i]), pos="center", size="footnotesize", color="muted")
    for j in range(5):
        a.label((j + 0.5, 3.05), f"y = {j}", pos="above", size="scriptsize")
        a.label((j + 0.5, -0.5), str(COLS[j]), pos="center", size="footnotesize", color="muted")
    a.label((5.5, 3.05), "p_X", pos="above", size="scriptsize", color="muted")
    a.label((-0.1, -0.5), "p_Y", pos="left", size="scriptsize", color="muted")
    a.caption = r"$16 \, p_{X,Y}(x, y)$"
    b.axes(-0.5, 4.5, 0, 0.6, xlabel="y", ylabel="", xticks=[0, 1, 2, 3, 4], yticks=[0.25, 0.5], origin=(-0.5, 0),
           yticklabels=[r"$\tfrac14$", r"$\tfrac12$"])
    for y, q in enumerate(COND):
        if q:
            b.polygon([(y - 0.3, 0), (y + 0.3, 0), (y + 0.3, float(q)), (y - 0.3, float(q))],
                      fill=tint("accent", 0.55), color="accent", width=0.5)
    b.polygon([(2, -0.1), (1.88, -0.15), (2.12, -0.15)], fill="ink", color="ink", width=0.4)
    b.text((2.15, -0.125), "mean", pos="right", size="scriptsize")
    b.caption = r"$p_{Y \mid X}(y \mid 1)$"
