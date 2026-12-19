"""S17, Chapter 12, fig:sgn-factors (01-sgn-chart.md).

y = 2x - 6 and y = 6 - 2x: both are 0 at x = 3, with opposite signs on each side.
"""
from mhb.figlib import WIDE, figure

f = lambda x: 2 * x - 6
g = lambda x: 6 - 2 * x
assert f(3) == g(3) == 0 and f(1) < 0 < f(5) and g(1) > 0 > g(5)


@figure("s17-sgn-factors", size=(WIDE, 2.4), aspect="auto", alt="Two lines through the point 3 on the x-axis. The line y equals 2x minus 6 rises: it is below the axis left of 3 and above it right of 3. The line y equals 6 minus 2x falls and does the opposite.")
def factors(c):
    c.axes(-0.3, 6.3, -6.5, 6.5, xticks=[1, 2, 3, 4, 5, 6], yticks=[-6, -4, -2, 2, 4, 6],
           yticklabels=["-6", "-4", "-2", "2", "4", ""], grid=True)
    c.label((0, 6), "6", pos="below left", size="footnotesize", gap=2.6)
    c.function(f, 0, 6, color="series1")
    c.function(g, 0, 6, color="series2", dash="dashed")
    c.point((3, 0), color="ink", r=2.0)
    c.label((5.6, f(5.6)), "y = 2x - 6", pos="left", size="footnotesize", color="series1", gap=6)
    c.label((5.6, g(5.6)), "y = 6 - 2x", pos="left", size="footnotesize", color="series2", gap=6)
