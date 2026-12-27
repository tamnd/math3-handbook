"""N23, Chapter 4, fig:taub-trapezoid. The trapezoid as a difference of two triangles.

The triangle of F_r is max(0, 1 - |xi|/r). The trapezoid is twice the triangle for 2r minus the triangle for r. The
program checks that it is 1 on [-r, r] and 0 outside [-2r, 2r].
"""

from mhb.figlib import FULL, figure


def tri(x, r):
    return max(0.0, 1 - abs(x) / r)


def trap(x):
    return 2 * tri(x, 2) - tri(x, 1)


for _i in range(-300, 301):
    _x = _i / 100
    if abs(_x) <= 1:
        assert abs(trap(_x) - 1) < 1e-12
    if abs(_x) >= 2:
        assert trap(_x) == 0

ALT = ("Three graphs over the axis from -2r to 2r. The dotted triangle has the height 1 and the base from -r to r. The "
       "dashed triangle has the height 2 and the base from -2r to 2r. The solid trapezoid is 1 between -r and r and "
       "falls on straight lines to 0 at -2r and 2r, where it lies on the sides of the dashed triangle.")


@figure("n23-taub-trapezoid", size=(FULL * 0.8, 2.1), aspect="auto", alt=ALT)
def trapezoid(c):
    c.axes(-2.7, 2.7, 0, 2.15, xlabel=r"\xi", ylabel="", xticks=[-2, -1, 1, 2], xticklabels=["-2r", "-r", "r", "2r"],
           yticks=[2], over=0.2, zero="")
    c.polyline([(-1, 0), (0, 1), (1, 0)], color="series3", width=1.1, dash="dotted")
    c.polyline([(-2.6, 0), (-2, 0), (-1, 1), (1, 1), (2, 0), (2.6, 0)], color="series1", width=1.8)
    c.polyline([(-2, 0), (0, 2), (2, 0)], color="series2", width=1.0, dash="dashed")
    c.label((0, 1), "1", pos="above left", size="footnotesize", gap=3)
    c.label((0.45, 1.55), r"2 \hat F_{2r}", pos="above right", size="scriptsize", color="series2", gap=3)
    c.label((-0.55, 0.45), r"\hat F_r", pos="right", size="scriptsize", color="series3", gap=5)
    c.label((1.5, 0.5), r"\hat V_r", pos="above right", size="scriptsize", color="series1", gap=3)
