"""S17, Chapter 3, fig:eo-reciprocal (02-eo-odd.md).

(a) y = 1/x, two branches. (b) y = x^3 + 1 (solid) and its half turn y = -((-x)^3 + 1) = x^3 - 1 (dashed).
"""
from mhb.figlib import FULL, figure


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

g = lambda x: x ** 3 + 1
h = lambda x: -g(-x)
assert h(0) == -1 and h(2) == 7


@figure("s17-eo-reciprocal", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt="Left: the two branches of y = 1 over x, one in the first quadrant and one in the third. Right: the cubic y = x cubed plus 1 through (0, 1), and a dashed copy through (0, -1), its half turn about the origin.")
def reciprocal(a, b):
    a.axes(-3.5, 3.5, -3.5, 3.5, xticks=[-1, 1, 3], yticks=[-3, -1, 1, 3], yticklabels=["", "-1", "1", "3"], halo=True)
    a.label((0, -3), "-3", pos="right", size="footnotesize", gap=2.6)
    a.function(lambda x: 1 / x, -3.5, -0.29, color="ink")
    a.function(lambda x: 1 / x, 0.29, 3.5, color="ink")
    a.point((1, 1), color="accent")
    a.point((-1, -1), color="accent")
    a.segment((-1, -1), (1, 1), color="muted", dash="dotted")
    a.caption = "$y = \\frac1x$ is odd"
    # the two graphs cross the x-axis at -1 and 1 and are flat at (0, 1) and (0, -1): the labels -1 and 1 of x
    # go above the axis, on the side away from the graphs, and the y-axis keeps only -3 and 3
    b.axes(-2.2, 2.2, -3.5, 3.5, xticks=[-2, -1, 1, 2], yticks=[-3, -1, 1, 3], xticklabels=["-2", "", "", "2"],
           yticklabels=["-3", "", "", "3"], halo=True)
    b.label((-1, 0), "-1", pos="above left", size="footnotesize", gap=2.6)
    b.label((1, 0), "1", pos="above left", size="footnotesize", gap=2.6)
    b.function(g, -2, 2, color="ink", ymax=3.5)
    b.function(h, -2, 2, color="accent", dash="dashed", ymax=3.5)
    b.point((0, 1), "(0, 1)", pos="below right", color="ink", size="footnotesize")
    b.caption = "$y = x^3 + 1$ is not odd"
