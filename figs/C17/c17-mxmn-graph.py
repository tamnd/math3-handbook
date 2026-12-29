"""C17, Chapter 5, fig:mxmn-graph. The ramp operator and its resolvent.

A x = {x - 1} for x < 0, A 0 = [-1, 1], A x = {x + 1} for x > 0 (the subdifferential of |x| + x^2/2).
The resolvent J_A sends x + u to x for u in A x: J_A y = (y + 1)/2 for y < -1, J_A y = 0 on [-1, 1],
J_A y = (y - 1)/2 for y > 1. So the vertical segment of gra A becomes the flat piece of gra J_A, and the
slope 1 becomes the slope 1/2.
"""

import numpy as np

from mhb.figlib import FULL, figure


def ja(y):
    if y < -1:
        return (y + 1) / 2
    if y > 1:
        return (y - 1) / 2
    return 0.0


# each pair (x, u) in gra A gives the pair (x + u, x) in gra J_A
for x in np.linspace(-1.5, 1.5, 61):
    us = [x - 1] if x < 0 else ([x + 1] if x > 0 else list(np.linspace(-1, 1, 21)))
    for u in us:
        assert abs(ja(x + u) - x) < 1e-12
# J_A is firmly nonexpansive on a grid
G = np.linspace(-3, 3, 61)
for s in G:
    for t in G:
        assert (ja(s) - ja(t)) ** 2 <= (s - t) * (ja(s) - ja(t)) + 1e-12

XA = 1.5                       # the left panel shows x in [-1.5, 1.5], so u runs over [-2.5, 2.5]
YJ = 3.0                       # the right panel shows y in [-3, 3]
assert abs(ja(YJ) - 1.0) < 1e-12 and abs(ja(-YJ) + 1.0) < 1e-12

ALT = ("Two panels. Left: the graph of A, a line of slope 1 that ends at (0, -1) on the left, a vertical "
       "segment from (0, -1) to (0, 1), and a line of slope 1 that starts at (0, 1) on the right. Right: the "
       "graph of J_A, a line of slope one half up to (-1, 0), a flat piece on the axis from (-1, 0) to (1, 0), "
       "and a line of slope one half after (1, 0).")


@figure("c17-mxmn-graph", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def graph(a, b):
    a.view(-1.9, 1.9, -2.9, 2.9)
    a.axes(-1.7, 1.7, -2.7, 2.7, xticks=[-1, 1], yticks=[-1, 1], over=0.0)
    a.path([(-XA, -XA - 1), (0, -1)], color="accent", width=1.4)
    a.path([(0, -1), (0, 1)], color="accent", width=1.4)
    a.path([(0, 1), (XA, XA + 1)], color="accent", width=1.4)
    a.point((0, 1), r=1.4, color="accent")
    a.point((0, -1), r=1.4, color="accent")
    a.label((0.9, 1.9), r"\operatorname{gra} A", pos="right", color="accent", gap=3)
    a.caption = r"$\operatorname{gra} A$"
    b.view(-3.4, 3.4, -1.6, 1.6)
    b.axes(-3.2, 3.2, -1.4, 1.4, xticks=[-1, 1], yticks=[-1, 1], over=0.0)
    b.path([(-YJ, ja(-YJ)), (-1, 0), (1, 0), (YJ, ja(YJ))], color="accent", width=1.4)
    b.point((-1, 0), r=1.4, color="accent")
    b.point((1, 0), r=1.4, color="accent")
    b.label((2.0, 0.5), r"\operatorname{gra} J_A", pos="above left", color="accent", gap=3)
    b.caption = r"$\operatorname{gra} J_A$"
