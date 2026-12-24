"""T8, Chapter 4, fig:dlwt-curve. The graph of y = e^x and the points of the grid with the step 1/8.

By the theorem the only algebraic point of the graph is (0, 1). The program checks that no other point of the grid is on the
graph, and that the nearest one in the vertical direction near x = 3/4 is (3/4, 17/8) with the distance 0.008.
"""

from math import exp

from mhb.figlib import figure

GRID = [(i / 8, j / 8) for i in range(-12, 11) for j in range(0, 27)]
OFF = {q: abs(exp(q[0]) - q[1]) for q in GRID}
assert OFF[(0, 1)] == 0 and all(d > 1e-3 for q, d in OFF.items() if q != (0, 1))
NEAR = (0.75, 17 / 8)
assert NEAR in OFF and round(OFF[NEAR], 3) == 0.008

ALT = ("The graph of e to the x over a grid of small points. The point (0, 1) on the graph is marked in color. The grid point "
       "(3/4, 17/8) seems to lie on the graph and is marked with a hollow circle.")


@figure("t8-dlwt-curve", size=(3.75, 3.3), alt=ALT)
def plot(c):
    c.view(-1.7, 1.75, -0.25, 3.65)
    c.axes(-1.5, 1.4, 0, 3.3, xlabel="x", ylabel="y", xticks=[-1, 1], yticks=[2, 3], over=0.1)
    for q in GRID:
        c.point(q, color="muted", r=0.5)
    c.function(exp, -1.5, 1.18, n=160, color="series1")
    c.point((0, 1), color="series2", r=2.6)
    c.label((0, 1), "(0, 1)", pos="above left", color="series2", size="footnotesize", halo=True, gap=5)
    c.point(NEAR, color="ink", hollow=True, r=2.8)
    c.label(NEAR, r"(\tfrac34, \tfrac{17}{8})", pos="left", size="footnotesize", halo=True, gap=6)
