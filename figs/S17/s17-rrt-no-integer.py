"""S17, Chapter 9, fig:rrt-no-integer (01-rrt-integer.md).

y = x^2 - 2. The integer candidates are +-1 and +-2, with the values -1 and 2. None is 0, so x^2 - 2 has no integer
root. The roots +-sqrt(2) lie between the candidates.
"""
from math import sqrt

from mhb.figlib import WIDE, figure

p = lambda x: x * x - 2
assert [p(d) for d in (-2, -1, 1, 2)] == [2, -1, -1, 2]
assert 1 < sqrt(2) < 2 and abs(p(sqrt(2))) < 1e-12


@figure("s17-rrt-no-integer", size=(WIDE, 2.6), aspect="auto", alt="The parabola y equals x squared minus 2. The points over minus 2, minus 1, 1 and 2 are marked, at the heights 2, minus 1, minus 1 and 2. The parabola crosses the x-axis between 1 and 2 and between minus 2 and minus 1, at plus and minus the square root of 2.")
def noint(c):
    c.axes(-2.6, 2.6, -2.6, 4.4, xticks=[-2, -1, 1, 2], yticks=[-2, -1, 1, 2, 3, 4], grid=True, xticklabels=["-2", "", "", "2"],
           yticklabels=["", "-1", "1", "2", "3", "4"])
    for d in (-1, 1):
        c.label((d, 0), f"{d}", pos="below", size="footnotesize", gap=2.6, halo=True)
    c.label((0, -2), "-2", pos="below left", size="footnotesize", gap=2.6)
    c.function(p, -2.45, 2.45, color="series1", ymax=4.4)
    for d in (-2, -1, 1, 2):
        c.segment((d, 0), (d, p(d)), color="muted", dash="dashed", width=0.6)
        c.point((d, p(d)), color="series1", r=2.0)
    for s in (1, -1):
        c.point((s * sqrt(2), 0), color="ink", r=2.2)
    c.label((sqrt(2), 0), "\\sqrt{2}", pos="above left", size="footnotesize")
    c.label((-sqrt(2), 0), "-\\sqrt{2}", pos="above right", size="footnotesize")
