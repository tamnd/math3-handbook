"""G11, Chapter 1, fig:clsp-lifting. The order of the steps when a homotopy of the square I^1 x I is lifted.

The square is cut by a 4 x 4 grid. The lift is known on the bottom strip I^1 x [0, 1/4] (shaded). On the next strip it is made first
over the five vertices of the grid of I^1 (the thick segments, step 1) and then over the four edges (the squares, step 2). The program
checks that the vertical segments and the squares together cover the strip, and that each square meets the done part in its bottom
edge and its two vertical sides.
"""

from mhb.figlib import FULL, figure

M = 4                          # the grid has M x M small squares
S = 0.9                        # the drawn side of a small square
VERTS = [i * S for i in range(M + 1)]
SQUARES = [(i * S, (i + 1) * S) for i in range(M)]
assert sum(b - a for a, b in SQUARES) == VERTS[-1] - VERTS[0]
for a, b in SQUARES:
    assert a in VERTS and b in VERTS          # the sides of each square lie over vertices, done in step 1

ALT = ("A square cut by a 4 by 4 grid, with the horizontal side labelled I to the 1 and the vertical side t. The bottom row of small "
       "squares is shaded as done. In the second row, the five vertical grid lines are thick and marked 1 beside their top ends, and the "
       "four small squares between them are marked 2.")


@figure("g11-clsp-lifting", size=(FULL, 2.3), alt=ALT)
def lifting(a):
    a.region([(0, 0), (M * S, 0), (M * S, S), (0, S)], color="series1", k=0.75)
    a.region([(0, S), (M * S, S), (M * S, 2 * S), (0, 2 * S)], color="series2", k=0.9)
    a.grid(0, M * S, 0, M * S, step=S, color="light")
    a.path([(0, 0), (M * S, 0), (M * S, M * S), (0, M * S)], color="muted", width=0.7, closed=True)
    for i, x in enumerate(VERTS):
        a.segment((x, S), (x, 2 * S), color="series2", width=2.2)
        # beside the top end, in the empty square above, so that no grid line runs through the label
        a.label((x, 2 * S), "1", pos="above left" if i == M else "above right", color="series2", size="footnotesize",
                gap=3)
    for x0, x1 in SQUARES:
        a.label(((x0 + x1) / 2, 1.5 * S), "2", pos="center", color="series2", size="footnotesize")
    a.text((M * S / 2, 0.5 * S), "done", color="series1", size="footnotesize")
    a.label((M * S / 2, 0), "I^1", pos="below", gap=4)
    a.label((0, 3.5 * S), "t", pos="left", gap=4)
    a.label((M * S, 2 * S), r"t = 2/4", pos="right", gap=3, size="footnotesize")
    a.label((M * S, S), r"t = 1/4", pos="right", gap=3, size="footnotesize")
