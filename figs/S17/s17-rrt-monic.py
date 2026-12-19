"""S17, Chapter 9, fig:rrt-monic (02-rrt-theorem.md).

y = x^3 - 3x + 1 is monic, so a rational root is an integer dividing 1. p(1) = -1 and p(-1) = 3, so there is no
rational root. The graph still crosses the axis three times: at irrational numbers near -1.879, 0.347 and 1.532.
"""
from mhb.figlib import WIDE, figure

p = lambda x: x**3 - 3 * x + 1
assert (p(1), p(-1)) == (-1, 3)
roots = (-1.8793852415718, 0.3472963553339, 1.5320888862380)
for r in roots:
    assert abs(p(r)) < 1e-9


@figure("s17-rrt-monic", size=(WIDE, 2.6), aspect="auto", alt="The graph of x cubed minus 3x plus 1. It crosses the x-axis three times, near minus 1.9, 0.35 and 1.5. The points of the graph over the candidates minus 1 and 1 are marked at the heights 3 and minus 1, off the axis.")
def monic(c):
    c.axes(-2.4, 2.4, -3.4, 4.2, xticks=[-2, -1, 1, 2], yticks=[-3, -1, 1, 3], grid=True, xticklabels=["", "-1", "", "2"])
    for x in (-2, 1):
        c.label((x, 0), f"{x}", pos="above", size="footnotesize", gap=2.6)
    c.function(p, -2.2, 2.05, color="series1", ymax=4.2)
    for r in roots:
        c.point((r, 0), color="ink", r=2.2)
    for d in (-1, 1):
        c.segment((d, 0), (d, p(d)), color="muted", dash="dashed", width=0.6)
        c.point((d, p(d)), color="series2", r=2.0)
    c.label((-1, 3), "f(-1) = 3", pos="above left", size="footnotesize", color="series2")
    c.label((1, -1), "f(1) = -1", pos="below right", size="footnotesize", color="series2")
