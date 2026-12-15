"""S9, Chapter 9, fig:prp-steep. Three proportional relationships, y = 0.5 x, y = x and y = 2 x: all go through the
origin, and above x = 1 they are at their constants 0.5, 1 and 2. A larger constant is a steeper line."""

from mhb.figlib import FULL, figure
from s9kit_prp import graph_at

LINES = [(0.5, "dotted"), (1, "dashed"), (2, "solid")]


@figure("s9-prp-steep", size=(FULL, 2.4), alt="Three lines from the origin: y equals 0.5 x dotted, y equals x dashed and y equals 2 x solid. A dashed vertical line at x equals 1 meets them at 0.5, 1 and 2.")
def steep(c):
    P = graph_at(c, (0, 0), 4, 6, 1, 1, 1.6, 0.5, xname="x", yname="y")
    for k, dash in LINES:
        xe = min(4, 6 / k)
        c.curve([P(0, 0), P(xe, k * xe)], color="accent" if k == 2 else "ink", width=1.0, dash=dash)
        c.point(P(1, k), color="accent", r=2.2)
        name = "y = x" if k == 1 else f"y = {k} \\times x"
        c.label(P(xe, k * xe), name, pos="right", size="footnotesize", gap=3.0)
    c.path([P(1, 0), P(1, 6)], color="muted", width=0.5, dash="dashed")
