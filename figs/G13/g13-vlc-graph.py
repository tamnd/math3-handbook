"""G13, Chapter 6, fig:vlc-graph. The graph of x -> x^2, and the graph of the inclusion into the line with two origins."""

from mhb.figlib import FULL, figure

GAP = 5.6
u = lambda x: x * x
PTS = [(x / 40, u(x / 40)) for x in range(-60, 61)]
assert PTS[60] == (0, 0) and PTS[0][1] == PTS[-1][1] == 2.25

ALT = ("Left, two axes and a parabola, which is a closed curve in the plane. Right, a diagonal line. A vertical axis "
       "stands at the far right. At the place of the zero it has two filled points, o_1 below and o_2 above. The "
       "diagonal line goes through the filled point (0, o_1). Just above this point is an open circle, the point (0, "
       "o_2).")


@figure("g13-vlc-graph", size=(FULL, 2.3), alt=ALT)
def graph(c):
    c.arrow((-1.9, 0), (2.0, 0), color="muted", width=0.7)
    c.arrow((0, -0.5), (0, 2.6), color="muted", width=0.7)
    c.curve(PTS, color="accent", width=1.4)
    c.label((2.0, 0), "x", pos="right", gap=4)
    c.label((0, 2.6), "y", pos="above", gap=4)
    c.label((1.5, 2.25), "\\Gamma_u", pos="right", gap=5, color="accent")
    x0, y0, e, d = GAP, 1.0, 0.13, 0.16
    c.arrow((x0 - 1.7, -0.5), (x0 + 1.9, -0.5), color="muted", width=0.7)
    c.label((x0 + 1.9, -0.5), "x", pos="right", gap=4)
    c.curve([(x0 - 1.35, y0 - d - 1.2), (x0 - 0.45, y0 - d - 0.4), (x0, y0 - d), (x0 + 0.45, y0 - d + 0.4), (x0 + 1.35, y0 - d + 1.2)],
            color="accent", width=1.4)
    c.point((x0, y0 - d), color="accent", r=2.6)
    c.point((x0, y0 + d), color="accent", hollow=True, r=2.6)
    c.label((x0, y0 - d), "(0, o_1)", pos="right", gap=8, size="footnotesize")
    c.label((x0, y0 + d), "(0, o_2)", pos="left", gap=8, size="footnotesize")
    c.label((x0 + 1.35, y0 - d + 1.2), "\\Gamma_u", pos="right", gap=5, color="accent")
    x1 = x0 + 3.2
    for s in (-1, 1):
        c.segment((x1, y0 + s * (d + 0.12)), (x1, y0 + s * 1.45), color="muted", width=0.9)
        c.point((x1, y0 + s * d), color="ink", r=2.0)
    c.label((x1, y0 + d), "o_2", pos="right", gap=6)
    c.label((x1, y0 - d), "o_1", pos="right", gap=6)
