"""G1, Chapter 11, fig:cplt-graph-metric. The interval (0, 1) as the closed graph of f(x) = 1/(x(1 - x)).

The curve is drawn for the x where f(x) <= 12, with dashed asymptotes at x = 0 and x = 1. The points x_n = 2^{-n}
for n = 1, 2, 3 are marked on the axis and on the graph, joined by dotted verticals; their heights f(x_n) are 4,
16/3 and 64/7, which the program checks. The axis is stretched by 8 in x so that the plot is readable.
"""

from mhb.figlib import FULL, figure

SX = 8.0  # horizontal stretch
YMAX = 12.0


def f(x):
    return 1 / (x * (1 - x))


X0 = (1 - (1 - 4 / YMAX) ** 0.5) / 2
assert abs(f(X0) - YMAX) < 1e-9
XS = [2.0 ** -n for n in (1, 2, 3)]
assert [round(f(x), 6) for x in XS] == [4.0, round(16 / 3, 6), round(64 / 7, 6)]
ALT = ("A U-shaped curve above the interval from 0 to 1 on a horizontal axis, rising steeply near both ends towards "
       "dashed vertical lines at 0 and 1. Three points x_1, x_2, x_3 at one half, one quarter and one eighth lie on "
       "the axis, close together near 0, and dotted vertical lines join them to their points on the curve, at "
       "heights 4, about 5.3 and about 9.1.")


@figure("g1-cplt-graph-metric", size=(FULL * 0.8, 2.3), aspect="auto", alt=ALT)
def graph_metric(c):
    c.segment((-0.6, 0), (SX + 0.6, 0), color="ink", width=0.6)
    for x in (0, 1):
        c.segment((SX * x, 0), (SX * x, YMAX), color="muted", width=0.6, dash="dashed")
        c.label((SX * x, 0), str(x), pos="below", size="scriptsize")
    n = 200
    pts = [(SX * (X0 + (1 - 2 * X0) * k / n), f(X0 + (1 - 2 * X0) * k / n)) for k in range(n + 1)]
    c.path(pts, color="accent", width=1.2)
    c.label((SX * 0.82, f(0.82)), r"\Gamma", pos="right", size="footnotesize", color="accent")
    for i, x in enumerate(XS, start=1):
        c.segment((SX * x, 0), (SX * x, f(x)), color="muted", width=0.5, dash="dotted")
        c.point((SX * x, 0), r=1.4)
        c.point((SX * x, f(x)), r=1.6, color="accent")
        c.label((SX * x, 0), f"x_{i}", pos="below", size="scriptsize")
    c.view(-0.8, SX + 0.8, -1.4, YMAX + 0.3)
