"""S17, Chapter 8, fig:rft-root-counts (03-rft-at-most-n.md).

Three cubics: x^3 - x has the roots -1, 0, 1; x^3 - x^2 - x + 1 = (x - 1)^2 (x + 1) has the roots -1 and 1;
x^3 + x = x(x^2 + 1) has the root 0 only. None has more than 3.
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

f1 = lambda x: x**3 - x
f2 = lambda x: x**3 - x**2 - x + 1
f3 = lambda x: x**3 + x
for x in range(-5, 6):
    assert f2(x) == (x - 1) ** 2 * (x + 1) and f3(x) == x * (x * x + 1)
assert [r for r in range(-5, 6) if f1(r) == 0] == [-1, 0, 1]
assert [r for r in range(-5, 6) if f2(r) == 0] == [-1, 1]
assert [r for r in range(-5, 6) if f3(r) == 0] == [0]


@figure("s17-rft-root-counts", size=(FULL, 2.2), panels=3, aspect="auto", share=False, alt="Three panels with the graphs of three cubics. The first crosses the x-axis three times, at minus 1, 0 and 1. The second crosses at minus 1 and touches the axis at 1. The third crosses only at 0.")
def counts(a, b, c):
    for pan, f, roots, cap in ((a, f1, (-1, 0, 1), "$x^3 - x$: 3 roots"),
                               (b, f2, (-1, 1), "$(x - 1)^2(x + 1)$: 2 roots"),
                               (c, f3, (0,), "$x^3 + x$: 1 root")):
        pan.axes(-1.8, 1.8, -2, 2, xticks=[-1, 1], yticks=[-1, 1], grid=True, xticklabels=["", ""],
                 zero="" if f is f3 else "0")
        side_ticks(pan, f, [-1, 1])
        if f is f3:
            pan.label((0, 0), "0", pos="above left", size="footnotesize", gap=2.6)
        pan.function(f, -1.7, 1.7, color="series1", ymax=2)
        for r in roots:
            pan.point((r, 0), color="ink", r=2.0)
        pan.caption = cap
