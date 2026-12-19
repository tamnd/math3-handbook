"""S24, Chapter 3, fig:ieq-reciprocal (01-ieq-rules.md).

The graph of y = 1/x and the line y = 2. The graph lies below the line for x < 0 and for x > 1/2; these parts of the
x-axis are thick. Multiplying 1/x < 2 by x loses the left part.
"""
from mhb.figlib import WIDE, figure

f = lambda x: 1 / x
assert f(0.5) == 2
assert all(f(x) < 2 for x in (-3, -1, -0.01, 0.51, 1, 3)) and all(f(x) >= 2 for x in (0.01, 0.2, 0.5))

ALT = ("Axes with x from minus 3 to 3 and y from minus 4 to 4. The two branches of y = 1/x, and the horizontal "
       "line y = 2, which meets the right branch at (1/2, 2). The x-axis is thick from the left edge up to 0, with an "
       "open circle at 0, and from 1/2 to the right edge, with an open circle at 1/2. There the curve is below the "
       "line.")


@figure("s24-ieq-reciprocal", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def reciprocal(c):
    c.axes(-3.2, 3.6, -4.2, 4.2, xticks=[-2, -1, 0.5, 1, 2, 3],
           xticklabels=["", "", r"\tfrac12", "1", "2", "3"], yticks=[-2])
    for x in (-2, -1):   # above the axis: the left branch runs just under it
        c.label((x, 0), str(x), pos="above", size="footnotesize", gap=2.6)
    c.function(f, -3.2, -0.25, n=200)
    c.function(f, 0.24, 3.2, n=200)
    c.segment((-3.2, 2), (3.2, 2), color="ink", dash="dashed")
    c.segment((-3.2, 0), (0, 0), color="accent", width=2.4)
    c.segment((0.5, 0), (3.2, 0), color="accent", width=2.4)
    c.point((0, 0), hollow=True, r=2.4, color="accent")
    c.point((0.5, 0), hollow=True, r=2.4, color="accent")
    c.point((0.5, 2), color="accent")
    c.label((0.5, 2), r"\left(\tfrac12, 2\right)", pos="above right", size="footnotesize")
    c.label((3.2, 2), r"y = 2", pos="above left", size="footnotesize")
    c.label((-2.2, -0.9), r"y = \tfrac{1}{x}", pos="below", size="footnotesize")
