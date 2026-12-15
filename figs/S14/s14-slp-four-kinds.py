"""S14, Chapter 2, fig:slp-four-kinds. Four small planes: the line y = 2x - 1 with the slope 2, the line
y = -1/2 x + 1 with the slope -1/2, the horizontal line y = 2 with the slope 0, and the vertical line x = 1, which
has no slope."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s14 import line, slope_triangle, vline

BOX = (-2, 3, -2, 3)
U = 0.25


def small_plane(c, at):
    """A small plane with a grid and short axes, without numbers, so that four of them fit in a row."""
    P = lambda p: (at[0] + float(p[0]) * U, at[1] + float(p[1]) * U)
    x0, x1, y0, y1 = BOX
    for k in range(x0, x1 + 1):
        c.path([P((k, y0)), P((k, y1))], color="light", width=0.4)
    for k in range(y0, y1 + 1):
        c.path([P((x0, k)), P((x1, k))], color="light", width=0.4)
    c.path([P((x0, 0)), P((x1 + 0.6, 0))], color="ink", width=0.7, arrow="->")
    c.path([P((0, y0)), P((0, y1 + 0.6))], color="ink", width=0.7, arrow="->")
    c.label(P((x1 + 0.6, 0)), "x", pos="below", size="footnotesize", gap=2)
    c.label(P((0, y1 + 0.6)), "y", pos="left", size="footnotesize", gap=2)
    return P


@figure("s14-slp-four-kinds", size=(FULL * 0.95, 1.75), alt="Four small coordinate planes in a row, each from -2 to 3. The first has a line going up to the right with a slope triangle of run 1 and rise 2, labelled slope 2. The second has a line going down to the right with a triangle of run 2 and rise -1, labelled slope -1/2. The third has a horizontal line, labelled slope 0. The fourth has a vertical line, labelled no slope.")
def four_kinds(c):
    gap = 1.55
    titles = [r"\text{slope } 2", r"\text{slope } -\tfrac{1}{2}", r"\text{slope } 0", r"\text{no slope}"]
    for k, title in enumerate(titles):
        P = small_plane(c, (k * gap, 0))
        if k == 0:
            line(c, P, 2, -1, BOX)
            assert slope_triangle(c, P, (1, 1), (2, 3), size="scriptsize") == 2
        elif k == 1:
            line(c, P, Fraction(-1, 2), 1, BOX)
            assert slope_triangle(c, P, (0, 1), (2, 0), size="scriptsize") == Fraction(-1, 2)
        elif k == 2:
            line(c, P, 0, 2, BOX)
        else:
            vline(c, P, 1, BOX)
        c.label(P((0.5, -2.2)), title, pos="below", size="footnotesize")
