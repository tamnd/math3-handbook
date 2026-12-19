"""S17, Chapter 9, fig:rrt-quotient (03-rrt-search.md).

(a) p = 2x^4 - x^3 - 8x^2 + x + 6 = (x - 1)(x + 1)(x - 2)(2x + 3), roots -3/2, -1, 1, 2.
(b) After the root 1, the quotient 2x^3 + x^2 - 7x - 6 = (x + 1)(x - 2)(2x + 3) keeps the other three roots.
"""
from fractions import Fraction as Fr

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

p = lambda x: 2 * x**4 - x**3 - 8 * x**2 + x + 6
q = lambda x: 2 * x**3 + x**2 - 7 * x - 6
for x in range(-5, 6):
    assert p(x) == (x - 1) * q(x)
    assert q(x) == (x + 1) * (x - 2) * (2 * x + 3)
R = [Fr(-3, 2), -1, 1, 2]
assert all(p(r) == 0 for r in R) and [r for r in R if q(r) == 0] == [Fr(-3, 2), -1, 2]


@figure("s17-rrt-quotient", size=(FULL, 2.5), panels=2, aspect="auto", share=False, alt="Two panels. On the left, a quartic crosses the x-axis at minus three halves, minus 1, 1 and 2. On the right, the cubic quotient after the division by x minus 1 crosses the axis at minus three halves, minus 1 and 2, but not at 1.")
def quot(a, b):
    a.axes(-2.1, 2.5, -12, 15, xticks=[-2, -1, 1, 2], yticks=[-5, 5, 10], grid=True, xticklabels=[""] * 4,
           yticklabels=["-5", "", "10"])
    side_ticks(a, p, [-2, -1, 1, 2])
    a.function(p, -2.0, 2.35, color="series1", ymax=15)
    for r in R:
        a.point((float(r), 0), color="ink", r=2.0)
    b.axes(-2.1, 2.5, -12, 15, xticks=[-2, -1, 1, 2], yticks=[-5, 5, 10], grid=True, xticklabels=[""] * 4,
           yticklabels=["", "5", "10"])
    side_ticks(b, q, [-2, -1, 1, 2], near=2)
    b.label((0, -5), "-5", pos="right", size="footnotesize", gap=2.6)
    b.function(q, -2.0, 2.45, color="series2", ymax=15)
    for r in R[:2] + R[3:]:
        b.point((float(r), 0), color="ink", r=2.0)
    a.caption = "$2x^4 - x^3 - 8x^2 + x + 6$"
    b.caption = "$2x^3 + x^2 - 7x - 6$"
