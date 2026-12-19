"""S17, Chapter 12, fig:sgn-abs (04-sgn-abs-roots.md).

y = |2x - 3| and y = x meet at x = 1 and x = 3; the V is below the line exactly on (1, 3).
"""
from mhb.figlib import WIDE, figure

v = lambda x: abs(2 * x - 3)
assert v(1) == 1 and v(3) == 3 and v(2) < 2 and v(0.5) > 0.5 and v(3.5) > 3.5


@figure("s17-sgn-abs", size=(WIDE, 2.6), aspect="auto", alt="A V-shaped graph, y equals the absolute value of 2x minus 3, with its corner at 1.5 on the x-axis, and the line y equals x. They meet at the points 1, 1 and 3, 3. A thick segment on the x-axis from 1 to 3 marks where the V is below the line.")
def absfig(c):
    c.axes(-0.6, 4.3, -0.6, 5, xticks=[1, 2, 3, 4], yticks=[1, 2, 3, 4], grid=True, yticklabels=["1", "2", "", "4"], zero="")
    c.label((0, 0), "0", pos="below right", size="footnotesize", gap=2.6)
    c.label((0, 3), "3", pos="left", size="footnotesize", gap=2.6, halo=True)
    c.function(v, -0.5, 4.0, color="series1", n=401)
    c.function(lambda x: x, -0.5, 4.3, color="series2", dash="dashed")
    c.segment((1, 0), (3, 0), color="series1", width=2.4)
    for p in ((1, 1), (3, 3)):
        c.point(p, color="ink", r=2.0)
    for r in (1, 3):
        c.point((r, 0), color="series1", hollow=True, r=2.2)
    c.label((0.25, v(0.25)), "y = |2x - 3|", pos="above right", size="footnotesize", color="series1", gap=3)
    c.label((4.1, 4.1), "y = x", pos="left", size="footnotesize", color="series2", gap=6)
