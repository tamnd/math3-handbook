"""S14, Chapter 4, fig:tpt-vertical. Left: the points (3, -1) and (3, 4) and the vertical line x = 3 through them.
Right: the points (-2, 3) and (4, 3) and the horizontal line y = 3 through them."""

from mhb.figlib import FULL, figure
from _s14 import dot, line, plane, vline
from halo_plane import halo   # the numbers of the axes on white boxes: a line runs through them

L_BOX = (-1, 5, -2, 5)
R_BOX = (-3, 5, -2, 5)
U = 0.3


@figure("s14-tpt-vertical", size=(FULL * 0.8, 2.1), alt="Two coordinate planes side by side. On the left, the dots (3, -1) and (3, 4) lie one above the other on a vertical line labelled x = 3. On the right, the dots (-2, 3) and (4, 3) lie side by side on a horizontal line labelled y = 3.")
def vertical(c):
    P = plane(halo(c), *L_BOX, ux=U, xevery=2, yevery=2)
    vline(c, P, 3, L_BOX, label="x = 3")
    for p in ((3, -1), (3, 4)):
        assert p[0] == 3
        dot(c, P, p, label=f"({p[0]}, {p[1]})", pos="left", size="scriptsize")
    Q = plane(halo(c), *R_BOX, ux=U, xevery=2, yevery=2, at=(U * (L_BOX[1] - R_BOX[0]) + 1.0, 0.0))
    line(c, Q, 0, 3, R_BOX, label="y = 3", pos="above")
    for p in ((-2, 3), (4, 3)):
        dot(c, Q, p, label=f"({p[0]}, {p[1]})", pos="below", check=(0, 3), size="scriptsize")
