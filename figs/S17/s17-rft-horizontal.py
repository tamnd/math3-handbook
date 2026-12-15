"""S17, Chapter 8, fig:rft-horizontal (03-rft-at-most-n.md).

y = x^4 - 5x^2 + 4 = (x^2 - 1)(x^2 - 4) has degree 4. The line y = 2 meets the graph 4 times, the line y = 5 twice,
and the line y = -3 not at all (the least value is -9/4). No horizontal line meets it more than 4 times.
"""
from math import sqrt

from mhb.figlib import WIDE, figure

p = lambda x: x**4 - 5 * x**2 + 4
m2 = [sqrt((5 - sqrt(17)) / 2), sqrt((5 + sqrt(17)) / 2)]
m5 = sqrt((5 + sqrt(29)) / 2)
for t in m2:
    assert abs(p(t) - 2) < 1e-9
assert abs(p(m5) - 5) < 1e-9
assert min(p(i / 1000) for i in range(-3000, 3001)) > -3


@figure("s17-rft-horizontal", size=(WIDE, 3.0), aspect="auto", alt="The graph of x to the fourth minus 5x squared plus 4, shaped like a W. The horizontal line y equals 2 meets it at four marked points, the line y equals 5 at two marked points, and the line y equals minus 3 lies below the graph and does not meet it.")
def horizontal(c):
    c.axes(-3, 3, -4, 7, xticks=[-2, -1, 1, 2], yticks=[-3, 2, 5], grid=True)
    c.function(p, -2.6, 2.6, color="series1", ymax=7)
    for y, xs in ((2, [-m2[1], -m2[0], m2[0], m2[1]]), (5, [-m5, m5]), (-3, [])):
        c.segment((-3, y), (3, y), color="series2", width=0.6, dash="dashed")
        for t in xs:
            c.point((t, y), color="ink", r=1.9)
        c.label((3, y), f"{len(xs)}", pos="right", size="footnotesize", color="series2")
