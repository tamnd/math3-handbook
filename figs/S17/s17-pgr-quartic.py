"""S17, Chapter 10, fig:pgr-quartic (04-pgr-sketch.md).

y = x^4 - 5x^2 + 4 = (x^2 - 1)(x^2 - 4); lowest points at x = +-sqrt(2.5), y = -9/4.
"""
import math

from mhb.figlib import figure

p = lambda x: x ** 4 - 5 * x ** 2 + 4
for x in (-2, -1, 1, 2):
    assert p(x) == 0
s = math.sqrt(2.5)
assert abs(p(s) + 9 / 4) < 1e-12 and p(0) == 4


@figure("s17-pgr-quartic", size=(3.4, 3.2), aspect="auto", alt="A W-shaped graph, symmetric about the y-axis. It comes down from the top left, crosses the x-axis at -2, has a lowest point at about (-1.58, -2.25), crosses at -1, rises to (0, 4), and mirrors this on the right, crossing at 1 and 2.")
def quartic(a):
    # the curve crosses the x-axis at the ticks: each tick label goes on the side where the curve is above the axis,
    # and the label 4 on the y-axis is left out, since the point (0, 4) carries it
    a.axes(-2.6, 2.6, -3, 6, xticks=[-2, -1, 1, 2], yticks=[-2, 2, 4], xticklabels=["", "", "", ""],
           yticklabels=["-2", "2", ""])
    for r in (-2, -1, 1, 2):
        a.label((r, 0), f"{r}", pos="below left" if p(r - 0.1) > 0 else "below right", size="footnotesize", gap=2.6)
    a.function(p, -2.5, 2.5, n=400, ymax=6, color="accent")
    for r in (-2, -1, 1, 2):
        a.point((r, 0), color="accent")
    a.point((0, 4))
    a.label((0, 4), "(0, 4)", pos="above right", gap=5, size="footnotesize")
    a.point((s, -2.25), color="ink")
    a.point((-s, -2.25), color="ink")
    a.label((s, -2.25), "y = -\\tfrac94", pos="below", size="footnotesize")
