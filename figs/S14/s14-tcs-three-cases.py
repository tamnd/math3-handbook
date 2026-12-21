"""S14, Chapter 6, fig:tcs-three-cases. Three systems side by side: lines that cross at (1, 2), parallel lines, and
two equations with the same line."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s14 import dot, line, meet, plane
from halo_plane import halo   # the numbers of the axes on white boxes: a line runs through them

H = Fraction(1, 2)
BOX = (-2, 4, -2, 4)
U = 0.4
GAP = 3.4


@figure("s14-tcs-three-cases", size=(FULL * 0.95, 2.3), alt="Three small coordinate planes side by side. In the first, the lines y = x + 1 and y = -x + 3 cross at the point (1, 2): one solution. In the second, the lines y = one half x + 2 and y = one half x - 1 are parallel: no solution. In the third, the equations x + 2y = 2 and 2x + 4y = 4 give one line, drawn solid with a dashed copy on top: infinitely many solutions.")
def three(c):
    words = ("one solution", "no solution", "infinitely many")
    for i in range(3):
        P = plane(halo(c), *BOX, ux=U, uy=U, xevery=2, yevery=2, at=(i * GAP, 0))
        if i == 0:
            line(c, P, 1, 1, BOX)
            line(c, P, -1, 3, BOX, dash="dashed")
            q = meet(1, 1, -1, 3)
            assert q == (1, 2)
            dot(c, P, q, label="(1, 2)", pos="right", size="scriptsize")
        elif i == 1:
            line(c, P, H, 2, BOX)
            line(c, P, H, -1, BOX, dash="dashed")
        else:
            # x + 2y = 2 and 2x + 4y = 4 both give y = -1/2 x + 1
            assert (Fraction(-1, 2), Fraction(2, 2)) == (Fraction(-2, 4), Fraction(4, 4))
            line(c, P, -H, 1, BOX, width=2.2)
            line(c, P, -H, 1, BOX, color="ink", dash="dashed", width=0.8)
        c.text(P((1, -2)), words[i], pos="below", size="footnotesize", gap=12)
