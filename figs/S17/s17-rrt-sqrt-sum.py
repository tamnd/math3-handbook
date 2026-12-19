"""S17, Chapter 9, fig:rrt-sqrt-sum (04-rrt-irrational.md).

y = x^4 - 10x^2 + 1 has the roots +-sqrt(2) +- sqrt(3) (about +-0.318 and +-3.146). Its only candidates are +-1, with
the value -8, so all four roots are irrational; one of them is sqrt(2) + sqrt(3).
"""
from math import sqrt

from mhb.figlib import WIDE, figure

p = lambda x: x**4 - 10 * x**2 + 1
R = [s * sqrt(2) + t * sqrt(3) for s in (1, -1) for t in (1, -1)]
for r in R:
    assert abs(p(r)) < 1e-9
assert p(1) == p(-1) == -8


@figure("s17-rrt-sqrt-sum", size=(WIDE, 2.8), aspect="auto", alt="The graph of x to the fourth minus 10x squared plus 1, shaped like a W. It crosses the x-axis at four points, near minus 3.15, minus 0.32, 0.32 and 3.15; the largest is the square root of 2 plus the square root of 3. The points over minus 1 and 1 are marked at the height minus 8.")
def ssum(c):
    c.axes(-3.6, 3.6, -26, 20, xticks=[-3, -2, -1, 1, 2, 3], yticks=[-24, -16, -8, 8, 16],
           xticklabels=["", "-2", "-1", "1", "2", "3"], grid=True)
    c.label((-3, 0), "-3", pos="below right", size="footnotesize", gap=2.6)
    c.function(p, -3.43, 3.43, color="series1", ymax=26)
    for r in R:
        c.point((r, 0), color="ink", r=2.0)
    for d in (1, -1):
        c.point((d, -8), color="series2", r=2.0)
    c.label((1, -8), "f(1) = -8", pos="right", size="footnotesize", color="series2")
    c.label((sqrt(2) + sqrt(3), 0), "\\sqrt{2} + \\sqrt{3}", pos="above left", size="footnotesize")
