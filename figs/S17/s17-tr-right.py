"""S17, Chapter 2, fig:tr-right (02-tr-left-right.md).

The broken line f (solid) and y = f(x - 2) (dashed): corners (-1, 1), (1, 3), (3, 0), (5, 2); domain [-1, 5].
"""
from mhb.figlib import WIDE, figure

K = [(-3, 1), (-1, 3), (1, 0), (3, 2)]
R = [(x + 2, y) for x, y in K]
assert R == [(-1, 1), (1, 3), (3, 0), (5, 2)]


@figure("s17-tr-right", size=(WIDE, 2.3), alt="The broken line of the chapter and a dashed copy moved two units to the right; an arrow shows the top corner moving from (-1, 3) to (1, 3).")
def right(a):
    a.axes(-4, 6, -0.5, 4, xticks=[-3, -1, 1, 3, 5], yticks=[1, 2, 3], yticklabels=["1", "", "3"], grid=True)
    a.label((0, 2), "2", pos="above left", size="footnotesize", gap=2.6)
    a.polyline(K, color="ink", width=1.2)
    a.polyline(R, color="accent", width=1.2, dash="dashed")
    a.segment((-1, 3.5), (1, 3.5), color="muted", arrow="->")
    a.label((1, 3.5), "+2", pos="right", size="footnotesize", color="muted")
    a.label((-3, 1), "f(x)", pos="left", size="footnotesize")
    a.label((5, 2), "f(x - 2)", pos="right", size="footnotesize", color="accent")
