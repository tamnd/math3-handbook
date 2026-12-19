"""S17, Chapter 10, fig:pgr-cubic (04-pgr-sketch.md).

y = x^3 - 3x + 2 = (x - 1)^2 (x + 2); top (-1, 4); y = 4 dotted meets at (2, 4).
"""
from mhb.figlib import figure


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

p = lambda x: x ** 3 - 3 * x + 2
for x in range(-4, 5):
    assert p(x) == (x - 1) ** 2 * (x + 2)
    assert p(x) - 4 == (x + 1) ** 2 * (x - 2)
assert p(-1) == 4 and p(2) == 4 and p(0) == 2


@figure("s17-pgr-cubic", size=(3.4, 3.2), aspect="auto", alt="The graph of y = x cubed - 3x + 2 comes up from the bottom left, crosses the x-axis at -2, reaches a top at (-1, 4), passes through (0, 2), touches the x-axis at 1 and rises again. A dotted horizontal line y = 4 touches the graph at (-1, 4) and meets it again at (2, 4).")
def cubic(a):
    a.axes(-2.8, 2.6, -3, 6.5, xticks=[-2, -1, 1, 2], yticks=[2, 4], xticklabels=["", "-1", "1", "2"], yticklabels=["2", ""])
    side_ticks(a, p, [-2])
    a.label((0, 4), "4", pos="left", size="footnotesize", gap=2.6, halo=True)
    a.segment((-2.8, 4), (2.6, 4), color="muted", dash="dotted")
    a.function(p, -2.7, 2.5, n=300, ymax=6.5, color="accent")
    a.point((-2, 0), color="accent")
    a.point((1, 0), color="accent")
    a.point((0, 2), color="ink")
    a.point((-1, 4), "(-1, 4)", pos="above", size="footnotesize")
    a.point((2, 4), "(2, 4)", pos="below right", size="footnotesize")
