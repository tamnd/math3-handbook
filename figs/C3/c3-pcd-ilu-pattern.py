"""C3, Chapter 13, fig:pcd-ilu-pattern. The nonzero patterns of L + U for the incomplete factors of the 5-point
matrix of the 8 by 8 grid at levels of fill 0, 1 and 2, and of the exact factors. The entries inside the pattern of
A are black and the fill is in the accent colour. The program checks that L, with its unit diagonal, has 176, 225,
267 and 519 nonzeros, that U has as many, and that level 0 keeps the pattern of A."""

from _pcd import grid, ilu
from _spm import spy
from mhb.figlib import WIDE, figure

A = grid(8)
PAT_A = {(i, j) for i, r in enumerate(A) for j in r}
PATS, COUNTS = {}, []
for lev in (0, 1, 2, 100):
    L, U = ilu(A, level=lev)
    PATS[lev] = {(i, j) for i, r in enumerate(L) for j in r} | {(i, j) for i, r in enumerate(U) for j in r}
    COUNTS.append((sum(len(r) for r in L) + 64, sum(len(r) for r in U)))
assert COUNTS == [(176, 176), (225, 225), (267, 267), (519, 519)]
assert PATS[0] == PAT_A

ALT = ("Four spy plots of 64 by 64 matrices side by side, for levels 0, 1 and 2 and the exact factors. The first "
       "has the five diagonals of A. Fill appears inside the band and grows level by level until the exact factors fill most of the band.")


@figure("c3-pcd-ilu-pattern", size=(WIDE, 1.9), aspect="equal", alt=ALT)
def ilu_pattern(c):
    for t, (lev, name) in enumerate(((0, "level 0"), (1, "level 1"), (2, "level 2"), (100, "exact"))):
        x0 = 1.25 * t
        spy(c, PATS[lev], 64, x0=x0, y0=0, size=1.0, mark=PATS[lev] - PAT_A)
        c.label((x0 + 0.5, 0), name, pos="below", size="footnotesize", math=False)
