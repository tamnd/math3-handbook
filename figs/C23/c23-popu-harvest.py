"""C23, Chapter 1, fig:popu-harvest. The growth rate g(x) = 0.4 x (1 - x/1000) of the fishery against two quotas and
one effort.

The quota H = 100 touches the parabola at x = 500, the quota H = 105 lies above it, and the effort line 0.2 x meets
it at x = 500 with the yield 100. The program checks these facts.
"""

from mhb.figlib import FULL, figure

R, K = 0.4, 1000.0


def g(x):
    return R * x * (1 - x / K)


assert abs(g(500) - 100) < 1e-12 and max(g(x) for x in range(0, 1001)) == 100
assert abs(0.2 * 500 - g(500)) < 1e-12 and all(g(x) < 105 for x in range(0, 1001))

ALT = ("A parabola over x from 0 to 1000 with its top at the point (500, 100). A horizontal line at height 100 "
       "touches the top, and a second horizontal line at height 105 lies wholly above the parabola. A straight line "
       "through the origin with slope 0.2 meets the parabola at its top.")


@figure("c23-popu-harvest", size=(0.8 * FULL, 2.3), aspect="auto", alt=ALT)
def harvest(c):
    c.axes(0, 1100, 0, 130, xlabel="x", ylabel="", xticks=[250, 500, 750, 1000], yticks=[50, 100], over=30)
    c.curve([(float(x), g(x)) for x in range(0, 1001, 10)], color="series1")
    c.segment((0, 100), (1050, 100), color="series2")
    c.segment((0, 105), (1050, 105), color="series2", dash="dashed")
    c.segment((0, 0), (600, 120), color="series3")
    c.point((500, 100))
    c.label((1050, 105), "H = 105", pos="above left", size="footnotesize", color="series2")
    c.label((1050, 100), "H = 100", pos="below left", size="footnotesize", color="series2")
    c.label((600, 120), "Ex,\\ E = 0.2", pos="right", size="footnotesize", color="series3")
    c.label((850, g(850)), "rx(1 - x/K)", pos="below left", size="footnotesize", color="series1")
