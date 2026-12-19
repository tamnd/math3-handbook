"""S17, Chapter 3, fig:eo-even (01-eo-even.md).

y = x^4 - 4x^2 + 3, even, with the roots +-1, +-sqrt 3 and the lowest points (+-sqrt 2, -1).
"""
import math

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

f = lambda x: x ** 4 - 4 * x * x + 3
r = math.sqrt(3)
assert f(1) == 0 and abs(f(r)) < 1e-12 and abs(f(math.sqrt(2)) + 1) < 1e-12 and f(-1.7) == f(1.7)


@figure("s17-eo-even", size=(WIDE, 2.6), aspect="auto", alt="A W-shaped curve, symmetric in the y-axis, with its top in the middle at (0, 3), two low points at height -1, and four roots at plus and minus 1 and plus and minus the square root of 3.")
def even(a):
    a.axes(-2.3, 2.3, -1.6, 4.4, xticks=[-2, -1, 1, 2], yticks=[-1, 1, 2, 3, 4], xticklabels=["", "", "", ""],
           yticklabels=["", "1", "2", "", "4"])
    side_ticks(a, f, [-2, -1, 1, 2])
    a.label((0, 3), "3", pos="above left", size="footnotesize", gap=2.6)
    a.label((0, -1), "-1", pos="left", size="footnotesize", gap=2.6, halo=True)
    a.function(f, -2.15, 2.15, color="ink", ymax=4.4)
    for x in (-r, -1, 1, r):
        a.point((x, 0), color="accent")
    a.point((-math.sqrt(2), -1), color="accent")
    a.point((math.sqrt(2), -1), color="accent")
    a.segment((-math.sqrt(2), -1), (math.sqrt(2), -1), color="muted", dash="dotted")
    a.label((2.1, f(2.1)), "y = x^4 - 4x^2 + 3", pos="left", size="footnotesize")
