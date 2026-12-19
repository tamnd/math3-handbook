"""S17, Chapter 12, fig:sgn-quartic (02-sgn-polynomial.md).

y = x^4 + x^3 - x - 1 = (x + 1)(x - 1)(x^2 + x + 1) is negative exactly on (-1, 1); the factor x^2 + x + 1
(dashed) has discriminant -3 and stays positive.
"""
from mhb.figlib import WIDE, figure

f = lambda x: x**4 + x**3 - x - 1
q = lambda x: x * x + x + 1
assert all(abs(f(x) - (x + 1) * (x - 1) * q(x)) < 1e-9 for x in (-2, -0.5, 0.3, 2))
assert 1 - 4 < 0 and min(q(i / 100) for i in range(-180, 131)) > 0
assert f(0) < 0 and f(-1.5) > 0 and f(1.2) > 0


@figure("s17-sgn-quartic", size=(WIDE, 2.6), aspect="auto", alt="The graph of a quartic that crosses the x-axis at minus 1 and 1 and is below the axis between them. A dashed parabola, y equals x squared plus x plus 1, stays above the axis. A thick segment on the x-axis marks the interval from minus 1 to 1.")
def quartic(c):
    c.axes(-2.0, 1.6, -2, 6, xticks=[-1.5, -1, -0.5, 0.5, 1, 1.5], yticks=[-1, 1, 2, 3, 4, 5], grid=True,
           xticklabels=["-1.5", "-1", "", "", "1", "1.5"], yticklabels=["", "", "2", "3", "4", "5"])
    for x in (-0.5, 0.5):
        c.label((x, 0), f"{x:g}", pos="above", size="footnotesize", gap=2.6)
    c.label((0, 1), "1", pos="left", size="footnotesize", gap=2.6, halo=True)
    c.function(f, -1.8, 1.32, color="series1", ymax=6)
    c.function(q, -1.8, 1.3, color="series2", dash="dashed")
    c.segment((-1, 0), (1, 0), color="series1", width=2.4)
    for r in (-1, 1):
        c.point((r, 0), color="series1", hollow=True, r=2.2)
    c.label((-1.75, f(-1.75)), "y = x^4 + x^3 - x - 1", pos="right", size="footnotesize", color="series1", gap=6)
    c.label((0.9, q(0.9)), "y = x^2 + x + 1", pos="left", size="footnotesize", color="series2")
