"""S17, Chapter 9, fig:rrt-opening (index.md).

y = 2x^3 + 3x^2 - 8x + 3 = (x - 1)(2x - 1)(x + 3). The rational root theorem allows only the eight numbers
+-1, +-3, +-1/2, +-3/2 as rational roots. Three of them are roots: -3, 1/2 and 1.
"""
from fractions import Fraction as Fr

from mhb.figlib import WIDE, figure

p = lambda x: 2 * x**3 + 3 * x**2 - 8 * x + 3
cands = [s * Fr(a, b) for s in (1, -1) for a in (1, 3) for b in (1, 2)]
assert len(set(cands)) == 8
roots = sorted(c for c in cands if p(c) == 0)
assert roots == [-3, Fr(1, 2), 1]
for x in range(-5, 6):
    assert p(x) == (x - 1) * (2 * x - 1) * (x + 3)


@figure("s17-rrt-opening", size=(WIDE, 3.0), aspect="auto", alt="The graph of a cubic that crosses the x-axis at minus 3, one half and 1. On the x-axis eight numbers are marked: plus or minus 1, 3, one half and three halves. The three crossing points are filled, the other five marks are hollow.")
def opening(c):
    c.axes(-3.7, 3.4, -20, 20, xticks=[-3, -1, 1, 3], yticks=[-10, 10], grid=True)
    c.function(p, -3.6, 1.95, color="series1", ymax=20)
    for v in cands:
        if v not in roots:
            c.point((float(v), 0), color="ink", hollow=True, r=2.2)
    for v in roots:
        c.point((float(v), 0), color="ink", r=2.2)
    c.label((0.5, 0), "\\tfrac{1}{2}", pos="above left", size="footnotesize")
    c.label((1.5, 0), "\\tfrac{3}{2}", pos="below", size="footnotesize")
    c.label((-1.5, 0), "-\\tfrac{3}{2}", pos="below", size="footnotesize")
    c.label((-0.5, 0), "-\\tfrac{1}{2}", pos="below", size="footnotesize")
