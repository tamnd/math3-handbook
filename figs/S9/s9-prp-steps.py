"""S9, Chapter 9, fig:prp-steps. The graph of y = 1.5 x with its staircase: each step goes 1 across and 1.5 up, so
the points lie on one straight line through the origin and (1, 1.5)."""

from mhb.figlib import FULL, figure
from _s9 import proportional_graph

K = 1.5
SX, SY = 1.6, 0.5


@figure("s9-prp-steps", size=(FULL, 2.4), alt="The line y equals 1.5 x on a grid from 0 to 4 across and 0 to 6 up, with a staircase under it: each step is 1 across and 1.5 up.")
def steps(c):
    proportional_graph(c, [0, 1, 2, 3, 4], K, xmax=4, ymax=6, xstep=1, ystep=1, sx=SX, sy=SY, xname="x", yname="y")
    P = lambda x, y: (x * SX, y * SY)  # noqa: E731
    for i in range(4):
        c.path([P(i, K * i), P(i + 1, K * i), P(i + 1, K * (i + 1))], color="ink", width=0.7, dash="dashed")
    c.label(P(0.5, 0), "1", pos="above", size="footnotesize", gap=2.0)
    c.label(P(1, 0.75), "1.5", pos="right", size="footnotesize", gap=2.0)
    c.label(P(2.5, 3), "1", pos="below", size="footnotesize", gap=2.0)
    c.label(P(3, 3.75), "1.5", pos="right", size="footnotesize", gap=2.0)
