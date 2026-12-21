"""S14, Chapter 7, fig:sub-cases. Left: y = 2x + 3 and 4x - 2y = 1 are parallel, and substitution gives -6 = 1.
Right: y = 2x + 3 and 4x - 2y = -6 are the same line, and substitution gives -6 = -6."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s14 import line, plane
from halo_plane import halo   # the numbers of the axes on white boxes: a line runs through them

BOX = (-3, 2, -2, 5)
U = 0.42
GAP = 3.4


@figure("s14-sub-cases", size=(FULL * 0.85, 2.7), alt="Two small coordinate planes side by side. In the left plane, the line y = 2x + 3 and the dashed line 4x - 2y = 1 are parallel; under it is the false equation -6 = 1 and the words no solution. In the right plane, the equations y = 2x + 3 and 4x - 2y = -6 give one line, drawn solid with a dashed copy on top; under it is the true equation -6 = -6 and the words infinitely many.")
def cases(c):
    m, b = 2, 3
    # 4x - 2y = r gives y = 2x - r/2; substitution gives 4x - 2(2x + 3) = -6 = r
    for i, r in enumerate((1, -6)):
        P = plane(halo(c), *BOX, ux=U, uy=U, xevery=2, yevery=2, at=(i * GAP, 0))
        b2 = Fraction(-r, 2)
        line(c, P, m, b, BOX, width=2.2 if b2 == b else 1.1, label="y = 2x + 3", at=-2.4, pos="left")
        if b2 == b:
            line(c, P, m, b2, BOX, color="ink", dash="dashed", width=0.8)
        else:
            line(c, P, m, b2, BOX, dash="dashed", label=f"4x - 2y = {r}", at=1.2, pos="right")
        eq = f"-6 = {r}"
        assert (4 * 0 - 2 * (2 * 0 + 3) == r) == (r == -6)
        c.label(P((Fraction(-1, 2), -2)), eq, pos="below", size="footnotesize", gap=24)
        c.text(P((Fraction(-1, 2), -2)), "infinitely many" if r == -6 else "no solution", pos="below",
               size="footnotesize", gap=38)
