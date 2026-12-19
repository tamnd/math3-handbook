"""S17, Chapter 8, fig:rft-shift (01-rft-remainder.md).

p(x) = x^3 - 4x^2 + x + 6 = (x - 4)(x^2 + 1) + 10. Moving the graph of p down by the remainder p(4) = 10 gives the
graph of (x - 4)(x^2 + 1), which crosses the x-axis at 4.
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

p = lambda x: x**3 - 4 * x**2 + x + 6
s = lambda x: (x - 4) * (x * x + 1)
for x in range(-4, 8):
    assert p(x) - 10 == s(x)


@figure("s17-rft-shift", size=(WIDE, 3.0), aspect="auto", alt="Two cubic graphs, one 10 units above the other. The lower graph, of (x minus 4) times (x squared plus 1), crosses the x-axis at 4. An arrow of length 10 joins the two graphs at x equals 1.5.")
def shift(c):
    c.axes(-1.5, 4.8, -16, 12, xticks=[-1, 1, 2, 3, 4], yticks=[-12, -8, -4, 4, 8], grid=True,
           xticklabels=["", "", "", "", ""], yticklabels=["-12", "-8", "", "4", "8"])
    side_ticks(c, p, [-1, 1, 2, 3])
    side_ticks(c, s, [4])
    c.label((0, -4), "-4", pos="left", size="footnotesize", gap=2.6, halo=True)
    c.function(p, -1.3, 4.45, color="series1", ymax=12)
    c.function(s, -0.9, 4.6, color="series2", ymax=12)
    c.arrow((1.5, p(1.5)), (1.5, s(1.5)), color="muted", width=0.6)
    c.label((1.5, (p(1.5) + s(1.5)) / 2 - 2), "10", pos="right", size="footnotesize")
    c.point((4, 0), color="ink", r=2.0)
    c.label((3.9, p(3.9)), "p(x)", pos="left", size="footnotesize", color="series1")
    c.label((2.6, s(2.6)), "p(x) - 10", pos="below", size="footnotesize", color="series2")
