"""S17, Chapter 10, fig:pgr-signs (03-pgr-signs.md).

y = (x + 2)(x - 1)^2 (x - 3) and its sign chart + - - + with marks at -2, 1, 3.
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

p = lambda x: (x + 2) * (x - 1) ** 2 * (x - 3)
assert p(0) == -6 and p(-3) > 0 and p(-1) < 0 and p(2) < 0 and p(4) > 0
assert min(p(-2 + k / 100) for k in range(300)) > -16.4


@figure("s17-pgr-signs", size=(4.2, 3.6), aspect="auto", alt="The graph of y = (x + 2)(x - 1) squared (x - 3) crosses the x-axis at -2, dips to about -16, rises to touch the axis at 1, dips again below the axis and crosses at 3. Under it a sign chart shows plus, minus, minus and plus on the four intervals cut by -2, 1 and 3.")
def signs(a):
    a.axes(-3, 4, -18, 18, xticks=[-2, 1, 3], yticks=[-10, 10], xticklabels=["", "", ""], yticklabels=["", "10"])
    side_ticks(a, p, [-2, 1, 3])
    a.label((0, -10), "-10", pos="right", size="footnotesize", gap=2.6)
    a.function(p, -2.9, 3.9, n=400, ymax=18, color="accent")
    a.point((0, -6), "-6", pos="right", size="footnotesize")
    y = -26
    a.segment((-3, y), (4, y), color="ink")
    for r in (-2, 1, 3):
        a.segment((r, y - 1.2), (r, y + 1.2), color="ink")
        a.label((r, y - 1.2), f"{r}", pos="below", size="footnotesize")
        a.segment((r, y + 1.2), (r, -0.3), color="muted", dash="dotted")
    for x, s in ((-2.5, "+"), (-0.5, "-"), (2, "-"), (3.5, "+")):
        a.label((x, y), s, pos="above", color="accent")
