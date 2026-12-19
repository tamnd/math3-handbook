"""S17, Chapter 9, fig:rrt-integer (01-rrt-integer.md).

y = x^3 - 7x - 6 = (x + 1)(x + 2)(x - 3). An integer root divides 6, so it is one of +-1, +-2, +-3, +-6.
The roots are -2, -1 and 3.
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

p = lambda x: x**3 - 7 * x - 6
divs = [d for d in range(-6, 7) if d != 0 and 6 % abs(d) == 0]
assert divs == [-6, -3, -2, -1, 1, 2, 3, 6]
assert [d for d in divs if p(d) == 0] == [-2, -1, 3]
for x in range(-6, 7):
    assert p(x) == (x + 1) * (x + 2) * (x - 3)


@figure("s17-rrt-integer", size=(WIDE, 2.8), aspect="auto", alt="The graph of x cubed minus 7x minus 6. On the x-axis the divisors of 6 between minus 3 and 3 are marked. The graph crosses the axis at the marks minus 2, minus 1 and 3; the marks 1, 2 and minus 3 are hollow.")
def integer(c):
    c.axes(-3.6, 3.9, -16, 16, xticks=[-3, -2, -1, 1, 2, 3], yticks=[-10, 10], grid=True, xticklabels=[""] * 6)
    side_ticks(c, p, [-3, -2, -1, 1, 2, 3], near=3)
    c.function(p, -3.3, 3.75, color="series1", ymax=16)
    for d in (-3, -2, -1, 1, 2, 3):
        c.point((d, 0), color="ink", hollow=p(d) != 0, r=2.2)
    c.label((2.0, p(2.0)), "f(2) = -12", pos="below right", size="footnotesize", color="series1")
    c.point((2, p(2)), color="series1", r=2.0)
