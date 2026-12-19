"""S17, Chapter 12, fig:sgn-opening (index.md).

y = x^3 - 2x^2 - 5x + 6 = (x + 2)(x - 1)(x - 3). Above the axis on (-2, 1) and (3, oo); the solution set of
f(x) > 0 is drawn as thick segments on the x-axis.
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

f = lambda x: (x + 2) * (x - 1) * (x - 3)
assert all(abs(f(x) - (x**3 - 2 * x**2 - 5 * x + 6)) < 1e-9 for x in (-3, -1, 0, 2, 5))
assert [f(0), f(2), f(4)] == [6, -4, 18]
assert f(-1) > 0 and f(2) < 0 and f(-2.5) < 0 and f(3.5) > 0


@figure("s17-sgn-opening", size=(WIDE, 2.8), aspect="auto", alt="The graph of a cubic that crosses the x-axis at minus 2, 1 and 3. The parts above the axis, between minus 2 and 1 and to the right of 3, are in colour; the parts below are grey. Thick segments on the x-axis mark the intervals from minus 2 to 1 and from 3 onwards.")
def opening(c):
    c.axes(-2.8, 4.2, -10, 12, xticks=[-2, -1, 1, 2, 3, 4], yticks=[-8, -4, 4, 8], grid=True,
           xticklabels=["", "-1", "", "2", "", "4"])
    side_ticks(c, f, [-2, 1, 3])
    c.function(f, -2.5, -2, color="muted", ymax=12)
    c.function(f, -2, 1, color="series1", ymax=12)
    c.function(f, 1, 3, color="muted", ymax=12)
    c.function(f, 3, 3.75, color="series1", ymax=12)
    c.segment((-2, 0), (1, 0), color="series1", width=2.4)
    c.segment((3, 0), (4.2, 0), color="series1", width=2.4)
    for r in (-2, 1, 3):
        c.point((r, 0), color="series1", hollow=True, r=2.2)
    c.label((1.9, 9), "y = (x + 2)(x - 1)(x - 3)", pos="center", size="footnotesize", color="series1")
