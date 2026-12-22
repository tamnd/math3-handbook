"""S17, Chapter 3, fig:eo-centre (05-eo-other-centres.md).

y = x^3 - 6x^2 + 9x - 4 with the centre (2, -2) and the pair (0, -4), (4, 0).
"""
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

f = lambda x: x ** 3 - 6 * x * x + 9 * x - 4
assert f(2) == -2 and f(0) == -4 and f(4) == 0 and all(f(2 - t) + f(2 + t) == -4 for t in [0.5, 1, 1.5, 2])


@figure("s17-eo-centre", size=(WIDE, 2.6), aspect="auto", alt="An S-shaped cubic curve with its centre (2, -2) marked; the points (0, -4) and (4, 0) on the curve are joined by a dotted segment whose midpoint is the centre.")
def centre(a):
    a.axes(-0.8, 4.8, -5, 1.5, xticks=[1, 2, 3, 4], yticks=[-4, -3, -2, -1, 1], xticklabels=["", "", "", ""], halo=True)
    side_ticks(a, f, [1, 2, 3, 4], near=1)
    a.function(f, -0.08, 4.08, color="ink")
    a.segment((0, -4), (4, 0), color="muted", dash="dotted")
    a.point((2, -2), "(2, -2)", pos="right", color="accent", size="footnotesize")
    a.point((0, -4), "(0, -4)", pos="right", color="accent", size="footnotesize")
    a.point((4, 0), "(4, 0)", pos="above left", color="accent", size="footnotesize")
