"""S15, Chapter 12, fig:sys-circle (04-sys-symmetric.md).

The circle x^2 + y^2 = 25 and the lines x + y = 7 (points (3, 4), (4, 3)), x + y = 1 (points (4, -3), (-3, 4)) and
x + y = 8 (no point), in the series colours.
"""
from mhb.figlib import HALF, figure

for p in [(3, 4), (4, 3), (4, -3), (-3, 4)]:
    assert p[0] ** 2 + p[1] ** 2 == 25


@figure("s15-sys-circle", size=(HALF, 2.8), alt="A circle of radius 5 about the origin and three parallel falling lines. The line x + y = 7 cuts the circle at (3, 4) and (4, 3). The line x + y = 1 cuts it at (4, -3) and (-3, 4). The line x + y = 8 passes outside the circle.")
def circle(c):
    c.axes(-7, 10.5, -7, 8.5, xticks=[-5, 5], yticks=[-5, 5])
    c.circle((0, 0), 5, color="ink")
    for s, col, x0, x1 in ((1, "series1", -5.5, 6.5), (7, "series2", -1, 8.5), (8, "series3", -0.2, 9.5)):
        c.segment((x0, s - x0), (x1, s - x1), color=col)
    c.label((6.5, -5.5), "x + y = 1", pos="right", size="footnotesize", color="series1")
    c.label((8.5, -1.5), "x + y = 7", pos="below left", size="footnotesize", color="series2")
    c.label((9.5, -1.5), "x + y = 8", pos="below right", size="footnotesize", color="series3")
    for p in ((3, 4), (4, 3)):
        c.point(p, color="series2")
    for p in ((4, -3), (-3, 4)):
        c.point(p, color="series1")
    c.label((3, 4), "(3, 4)", pos="left", size="footnotesize")
    c.label((4, 3), "(4, 3)", pos="below", size="footnotesize")
    c.label((4, -3), "(4, -3)", pos="right", size="footnotesize")
    c.label((-3, 4), "(-3, 4)", pos="left", size="footnotesize")
