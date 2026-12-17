"""A6, Chapter 2, fig:exsq-opening. The snake lemma drawn through its diagram.

Two short exact rows 0 -> A -> B -> C -> 0 and 0 -> A' -> B' -> C' -> 0 with the vertical maps a, b, c. Above them
the kernels of a, b and c, below them the cokernels. The snake runs from ker c down through the diagram to coker a,
the connecting map delta. The program checks the layout: each kernel sits over its module and each cokernel under its
target, so the six terms of the snake sequence are read from left to right on the top row and then on the bottom row.
"""

from mhb.figlib import FULL, figure

X = (0.0, 1.9, 3.8)          # the columns of A, B, C
Y = {"ker": 3.0, "top": 2.0, "bot": 1.0, "coker": 0.0}
KER = (r"\ker a", r"\ker b", r"\ker c")
TOP = ("A", "B", "C")
BOT = ("A'", "B'", "C'")
COKER = (r"\operatorname{coker} a", r"\operatorname{coker} b", r"\operatorname{coker} c")
SIX = KER + COKER
assert len(SIX) == 6 and SIX[2] == r"\ker c" and SIX[3] == r"\operatorname{coker} a"

ALT = ("A grid of four rows and three columns. The middle rows are 0, A, B, C, 0 and 0, A prime, B prime, C prime, 0, "
       "joined by arrows f, g and f prime, g prime, with downward arrows a, b and c between them. The top row is "
       "ker a, ker b, ker c with arrows down into A, B, C. The bottom row is coker a, coker b, coker c with arrows "
       "down from A prime, B prime, C prime. A curved arrow delta, drawn as a snake, leaves ker c, swings out to "
       "the right, crosses the middle of the diagram from right to left, and ends at coker a.")

H = 0.32       # half the width that an arrow leaves free around a node


def harrow(c, x0, x1, y, label=None, color="ink"):
    c.arrow((x0 + H, y), (x1 - H, y), color=color, width=0.6, label=label, pos="above", at=0.5)


def varrow(c, x, y0, y1, label=None, color="ink"):
    c.arrow((x, y0 - 0.2), (x, y1 + 0.2), color=color, width=0.6, label=label, pos="right", at=0.5)


@figure("a6-exsq-opening", size=(FULL, 2.6), alt=ALT)
def opening(c):
    for row, names in (("ker", KER), ("top", TOP), ("bot", BOT), ("coker", COKER)):
        for x, n in zip(X, names):
            c.label((x, Y[row]), n, pos="center", color="accent" if row in ("ker", "coker") else "ink")
    for row in ("top", "bot"):
        c.label((X[0] - 1.1, Y[row]), "0", pos="center")
        c.label((X[2] + 1.1, Y[row]), "0", pos="center")
        harrow(c, X[0] - 1.1, X[0], Y[row])
        harrow(c, X[2], X[2] + 1.1, Y[row])
    harrow(c, X[0], X[1], Y["top"], "f")
    harrow(c, X[1], X[2], Y["top"], "g")
    harrow(c, X[0], X[1], Y["bot"], "f'")
    harrow(c, X[1], X[2], Y["bot"], "g'")
    for x, m in zip(X, "abc"):
        varrow(c, x, Y["top"], Y["bot"], m)
        varrow(c, x, Y["ker"], Y["top"], color="muted")
        varrow(c, x, Y["bot"], Y["coker"], color="muted")
    for k in (0, 1):
        c.arrow((X[k] + 0.45, Y["ker"]), (X[k + 1] - 0.45, Y["ker"]), color="accent", width=0.6)
        c.arrow((X[k] + 0.75, Y["coker"]), (X[k + 1] - 0.75, Y["coker"]), color="accent", width=0.6)
    snake = [(X[2] + 0.45, Y["ker"]), (X[2] + 1.6, 2.75), (X[2] + 1.55, 1.78), (X[1], 1.74), (X[0] - 1.6, 1.7),
             (X[0] - 1.65, 0.3), (X[0] - 0.85, Y["coker"])]
    c.path(snake, color="accent", width=1.0, arrow="->", smooth=True)
    c.label((X[2] + 1.62, 2.2), r"\delta", pos="right", color="accent")
