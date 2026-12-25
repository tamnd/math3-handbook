"""G7, Chapter 4, fig:vdim-diagonal. X x Y and the diagonal, for two finite subsets X and Y of a line.

X = {1, 3, 4, 6} and Y = {2, 3, 5, 6}. The program checks that the points of X x Y on the diagonal are the points (p, p)
with p in the intersection {3, 6}.
"""

from mhb.figlib import WIDE, figure, style

X, Y = [1, 3, 4, 6], [2, 3, 5, 6]
ON = [(x, y) for x in X for y in Y if x == y]
assert ON == [(p, p) for p in sorted(set(X) & set(Y))] == [(3, 3), (6, 6)]

ALT = ("Two axes with four marked points X on the horizontal one and four marked points Y on the vertical one, and the grid "
       "of the sixteen pairs. The diagonal passes through two of the pairs, which are drawn as large dots.")


@figure("g7-vdim-diagonal", size=(WIDE * 0.55, 2.4), alt=ALT)
def diagonal(c):
    c.view(-0.9, 8.1, -0.9, 7.7)
    c.axes(0, 7, 0, 7, xlabel="", ylabel="", xticks=(), yticks=(), zero="")
    for x in X:
        c.segment((x, 0), (x, 6), color="light", width=style.CONSTR)
        c.point((x, 0))
    for y in Y:
        c.segment((0, y), (6, y), color="light", width=style.CONSTR)
        c.point((0, y))
    c.segment((0, 0), (7, 7), color="ink", width=style.VECTOR, dash="dashed")
    for x in X:
        for y in Y:
            if x != y:
                c.point((x, y), color="muted", hollow=True)
    for p in ON:
        c.point(p, color="accent", r=3.2)
    c.label((7.35, 0), "X", pos="right")
    c.label((0, 7.35), "Y", pos="left")
    c.label((6, 6), "(p, p)", pos="right", size="footnotesize", gap=6)
    c.label((6, 0), "p", pos="below", size="footnotesize", gap=4)
    c.label((0, 6), "p", pos="left", size="footnotesize", gap=4)
    c.label((7, 7), "x = y", pos="right", size="footnotesize")
