"""N23, Chapter 9, fig:bsfn-paths. The path of Schlaefli in the plane of s and in the plane of tau = Log s."""

import math

from mhb.figlib import FULL, figure

GAP = 0.13
L = 3.1
A0 = math.pi - math.asin(GAP)

ALT = ("Left: the plane of s with a thick cut from the origin to the left. A path comes from the left edge below the cut, runs "
       "to the unit circle, goes around it against the clock, and returns to the left edge above the cut. Right: the plane of "
       "tau. A path comes from the right at the height minus pi, goes up along the imaginary axis from minus i pi to i pi, "
       "and returns to the right at the height pi.")


@figure("n23-bsfn-paths", size=(FULL * 0.95, 2.6), alt=ALT, panels=2, share=False)
def paths(left, right):
    c = left
    c.view(-L, 2.0, -1.75, 1.75)
    c.segment((0, 0), (2.0, 0), color="muted", width=0.5)
    c.segment((0, -1.7), (0, 1.7), color="muted", width=0.5)
    c.segment((-L, 0), (0, 0), color="ink", width=2.2)
    c.point((0, 0), color="ink", r=2.0)
    end = (math.cos(A0), math.sin(A0))
    for s in (1, -1):
        pts = [(-L, s * GAP), (end[0], s * GAP)]
        c.segment(*(pts if s < 0 else pts[::-1]), color="series1", width=1.3)
    circle = [(math.cos(-A0 + 2 * A0 * j / 160), math.sin(-A0 + 2 * A0 * j / 160)) for j in range(161)]
    c.path(circle, color="series2", width=1.3)
    c.path([(-2.4, -GAP), (-1.9, -GAP)], color="series1", width=1.3, arrow="->")
    c.path([(-1.75, GAP), (-2.25, GAP)], color="series1", width=1.3, arrow="->")
    c.path(circle[96:104], color="series2", width=1.3, arrow="->")
    c.label((1, 0), "1", pos="below right", size="footnotesize")
    c.label((0, 0), "0", pos="below right", size="footnotesize")
    c.label((1.75, 1.6), "s", pos="center", size="small")
    c.label((-2.1, -GAP), "e^{t - i\\pi}", pos="below", size="footnotesize", color="series1", gap=5)
    c.label((-2.1, GAP), "e^{t + i\\pi}", pos="above", size="footnotesize", color="series1", gap=5)
    c.label((math.cos(-0.9), math.sin(-0.9)), "e^{i\\theta}", pos="below right", size="footnotesize", color="series2", gap=3)
    d = right
    h = 1.3
    d.view(-1.1, 4.0, -1.75, 1.75)
    d.segment((-1.1, 0), (4.0, 0), color="muted", width=0.5)
    d.segment((0, -1.7), (0, 1.7), color="muted", width=0.5)
    d.path([(4.0, -h), (0, -h)], color="series1", width=1.3)
    d.path([(0, h), (4.0, h)], color="series1", width=1.3)
    d.path([(0, -h), (0, h)], color="series2", width=1.3)
    d.path([(2.6, -h), (2.0, -h)], color="series1", width=1.3, arrow="->")
    d.path([(1.8, h), (2.4, h)], color="series1", width=1.3, arrow="->")
    d.path([(0, 0.35), (0, 0.75)], color="series2", width=1.3, arrow="->")
    d.label((0, h), "i\\pi", pos="left", size="footnotesize", gap=4)
    d.label((0, -h), "-i\\pi", pos="left", size="footnotesize", gap=4)
    d.label((0, 0), "0", pos="below left", size="footnotesize")
    d.label((3.8, 0.35), "\\tau", pos="center", size="small")
    d.label((2.2, -h), "t - i\\pi", pos="above", size="footnotesize", color="series1", gap=5)
    d.label((2.2, h), "t + i\\pi", pos="below", size="footnotesize", color="series1", gap=5)
    d.label((0, -0.55), "i\\theta", pos="right", size="footnotesize", color="series2", gap=5)
