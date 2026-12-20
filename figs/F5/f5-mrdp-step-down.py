"""F5, Chapter 13, fig:mrdp-step-down. The step-down lemma for a = 2 and n = 3, with x_3 = 26.

The residues x_j(2) mod 26 for j = 0, ..., 11 come from pell. The program checks that the row is symmetric,
x_j = x_(12 - j) for 0 < j < 12, that no other two residues agree, and that step_down, the mirror of StepDown, finds
j = 2 and j = 10 for i = 2. Arcs join the equal residues, and the two cells of x_2 are filled.
"""
from f5mrdp import pell, step_down

from mhb.figlib import FULL, figure, tint

A, NN, I = 2, 3, 2
X, _ = pell(A, 4 * NN - 1)
M = X[NN]
assert M == 26
RES = [v % M for v in X]
assert RES == [1, 2, 7, 0, 19, 24, 25, 24, 19, 0, 7, 2]
assert all((RES[i] == RES[j]) == (i + j == 4 * NN and i > 0) for i in range(4 * NN) for j in range(i + 1, 4 * NN))
assert step_down(X, NN, I) == [2, 10]

ALT = ("Two rows of 12 cells. Top: j from 0 to 11. Bottom: x_j mod 26, that is 1, 2, 7, 0, 19, 24, 25, 24, 19, 0, "
       "7, 2. Arcs below join the cells j and 12 - j, which hold equal residues. The cells j = 2 and j = 10, with "
       "residue 7, are filled.")

W, H = 0.7, 0.42


@figure("f5-mrdp-step-down", size=(FULL, 1.4), alt=ALT)
def step_down_fig(c):
    c.label((-0.1, H / 2), "j", pos="left", size="scriptsize")
    c.label((-0.1, -H / 2), r"x_j \bmod 26", pos="left", size="scriptsize")
    for j, r in enumerate(RES):
        fill = tint("accent", 0.6) if j in step_down(X, NN, I) else "white"
        c.path([(j * W, -H), ((j + 1) * W, -H), ((j + 1) * W, 0), (j * W, 0)], closed=True, color="muted",
               width=0.3, fill=fill)
        c.label(((j + 0.5) * W, -H / 2), str(r), pos="center", size="scriptsize")
        c.label(((j + 0.5) * W, H / 2), str(j), pos="center", size="scriptsize", color="muted")
    for j in range(1, 2 * NN):
        x0, x1 = (j + 0.5) * W, (4 * NN - j + 0.5) * W
        depth = 0.12 * (2 * NN - j) + 0.1
        c.curve([(x0 + (x1 - x0) * t / 20, -H - depth * (1 - (2 * t / 20 - 1) ** 2)) for t in range(21)],
                color="accent" if j == I else "muted", width=0.4)
