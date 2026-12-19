"""S17, Chapter 9, fig:rrt-opening (index.md).

y = 2x^3 + 3x^2 - 8x + 3 = (x - 1)(2x - 1)(x + 3). The rational root theorem allows only the eight numbers
+-1, +-3, +-1/2, +-3/2 as rational roots. Three of them are roots: -3, 1/2 and 1.
"""
from fractions import Fraction as Fr

from mhb.figlib import WIDE, figure


def side_ticks(c, f, xs, d=0.1, names=None, near=float("inf")):
    """The tick labels of x on the side of the x-axis away from the graph of f near each tick: below where the
    graph is above the axis on both sides or more than `near` below it, above where it is just below, and on the
    side where it is above at a root."""
    for i, x in enumerate(xs):
        left, right = f(x - d) > 0, f(x + d) > 0
        if left == right:
            pos = "below" if left or abs(f(x)) > near else "above"
        else:
            pos = "below left" if left else "below right"
        c.label((x, 0), names[i] if names else f"{x:g}", pos=pos, size="footnotesize", gap=2.6)

p = lambda x: 2 * x**3 + 3 * x**2 - 8 * x + 3
cands = [s * Fr(a, b) for s in (1, -1) for a in (1, 3) for b in (1, 2)]
assert len(set(cands)) == 8
roots = sorted(c for c in cands if p(c) == 0)
assert roots == [-3, Fr(1, 2), 1]
for x in range(-5, 6):
    assert p(x) == (x - 1) * (2 * x - 1) * (x + 3)


@figure("s17-rrt-opening", size=(WIDE, 3.0), aspect="auto", alt="The graph of a cubic that crosses the x-axis at minus 3, one half and 1. On the x-axis eight numbers are marked: plus or minus 1, 3, one half and three halves. The three crossing points are filled, the other five marks are hollow.")
def opening(c):
    c.axes(-3.7, 3.4, -20, 20, xticks=[-3, -1, 1, 3], yticks=[-10, 10], grid=True, xticklabels=["", "", "", ""])
    side_ticks(c, p, [-3, -1, 1, 3])
    c.function(p, -3.6, 1.95, color="series1", ymax=20)
    for v in cands:
        if v not in roots:
            c.point((float(v), 0), color="ink", hollow=True, r=2.2)
    for v in roots:
        c.point((float(v), 0), color="ink", r=2.2)
    c.label((0.5, 0), "\\tfrac{1}{2}", pos="below left", size="footnotesize")
    c.label((1.5, 0), "\\tfrac{3}{2}", pos="below", size="footnotesize")
    c.label((-1.5, 0), "-\\tfrac{3}{2}", pos="below", size="footnotesize")
    c.label((-0.5, 0), "-\\tfrac{1}{2}", pos="below", size="footnotesize")
