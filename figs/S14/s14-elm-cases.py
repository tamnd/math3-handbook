"""S14, Chapter 8, fig:elm-cases. Left: x + 2y = 5 and 2x + 4y = 7 are parallel, and elimination gives 0 = -3.
Right: 3x - y = 2 and 6x - 2y = 4 are one line, and elimination gives 0 = 0."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s14 import line, plane
from halo_plane import halo   # the numbers of the axes on white boxes: a line runs through them

BOX = (-1, 4, -2, 4)
U = 0.42
GAP = 3.2


@figure("s14-elm-cases", size=(FULL * 0.85, 2.7), alt="Two small coordinate planes side by side. In the left plane, the lines x + 2y = 5 and 2x + 4y = 7 are parallel and fall gently; under them is 0 = -3 and the words no solution. In the right plane, the equations 3x - y = 2 and 6x - 2y = 4 give one steep line, drawn solid with a dashed copy on top; under it is 0 = 0 and the words infinitely many.")
def cases(c):
    H = Fraction(1, 2)
    # left: y = -x/2 + 5/2 and y = -x/2 + 7/4; 2 * (x + 2y) - (2x + 4y) gives 0 = 10 - 7
    P = plane(halo(c), *BOX, ux=U, uy=U, xevery=2, yevery=2)
    line(c, P, -H, Fraction(5, 2), BOX, label="x + 2y = 5", at=2, pos="above right")
    line(c, P, -H, Fraction(7, 4), BOX, dash="dashed", label="2x + 4y = 7", at=4, pos="below left")
    assert 7 - 2 * 5 == -3
    # right: both give y = 3x - 2
    Q = plane(halo(c), *BOX, ux=U, uy=U, xevery=2, yevery=2, at=(GAP, 0))
    assert (Fraction(6, 2), Fraction(-4, 2)) == (3, -2)
    line(c, Q, 3, -2, BOX, width=2.2, label="3x - y = 2", at=2, pos="right")
    line(c, Q, 3, -2, BOX, color="ink", dash="dashed", width=0.8)
    for R, eq, words in ((P, "0 = -3", "no solution"), (Q, "0 = 0", "infinitely many")):
        c.label(R((Fraction(3, 2), -2)), eq, pos="below", size="footnotesize", gap=14)
        c.text(R((Fraction(3, 2), -2)), words, pos="below", size="footnotesize", gap=28)
