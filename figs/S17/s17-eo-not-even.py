"""S17, Chapter 3, fig:eo-not-even (01-eo-even.md).

(a) y = x^2 + 2x with the points (1, 3) and (-1, -1). (b) y = x^2 on [-1, 2] with filled end points.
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

f = lambda x: x * x + 2 * x
assert f(1) == 3 and f(-1) == -1


@figure("s17-eo-not-even", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt="Left: a parabola with its lowest point at (-1, -1) and the point (1, 3) marked; the two marked points have different heights. Right: a piece of the parabola y = x squared from x = -1 to x = 2, with filled dots at both ends.")
def not_even(a, b):
    a.axes(-3.2, 2, -1.6, 4.5, xticks=[-3, -2, -1, 1], yticks=[-1, 1, 2, 3, 4], xticklabels=["", "", "", ""], zero="")
    side_ticks(a, f, [-3, -2, -1, 0, 1])
    a.function(f, -3.1, 1.2, color="ink", ymax=4.5)
    a.point((1, 3), "(1, 3)", pos="right", color="accent", size="footnotesize")
    a.point((-1, -1), "(-1, -1)", pos="below left", color="accent", size="footnotesize")
    a.caption = "$y = x^2 + 2x$"
    b.axes(-2.5, 2.5, -0.5, 4.5, xticks=[-2, -1, 1, 2], yticks=[1, 2, 3, 4])
    b.function(lambda x: x * x, -1, 2, color="ink")
    b.point((-1, 1), color="ink")
    b.point((2, 4), color="ink")
    b.segment((-1, 0), (2, 0), color="accent", width=2.2)
    b.caption = "$y = x^2$ on $[-1, 2]$"
