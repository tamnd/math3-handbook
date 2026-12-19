"""N3, Chapter 12, fig:bv-xsin.

The function x sin(1/x) on [0, 0.4], between the lines y = x and y = -x. At the points x_k = 1/((k + 1/2) pi) it
touches the lines, with the value (-1)^k x_k. The dots mark x_1, ..., x_12, and the dashed polygon joins them, so its
vertical steps are x_k + x_(k+1).

The method: the program samples the curve with 1/x on a fine grid, checks that the curve stays between the lines,
and checks the touching values and the bound x_k + x_(k+1) >= 2/(pi (k + 2)).
"""

import math

from mhb.figlib import FULL, figure


def f(x):
    return x * math.sin(1 / x) if x > 0 else 0.0


U = [2.5 + 0.04 * i for i in range(int((160 - 2.5) / 0.04) + 1)]
PTS = [(1 / u, f(1 / u)) for u in reversed(U)]
PTS = [(0.0, 0.0)] + PTS
assert all(abs(y) <= x + 1e-15 for x, y in PTS)
XK = [1 / ((k + 0.5) * math.pi) for k in range(1, 13)]
for k, x in enumerate(XK, start=1):
    assert abs(f(x) - (-1) ** k * x) < 1e-12
    assert x + 1 / ((k + 1.5) * math.pi) >= 2 / (math.pi * (k + 2))
ALT = ("A graph that oscillates between the lines y = x and y = -x, drawn dashed, with faster and faster swings as x "
       "approaches 0. Dots mark the points where the graph touches the lines, and a dashed zigzag joins them.")


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("n3-bv-xsin", size=(FULL * 0.85, 2.2), aspect="auto", alt=ALT)
def xsin(a):
    halo_axes(a, 0, 0.42, -0.25, 0.25, xlabel="x", ylabel="", xticks=[0.1, 0.2, 0.3, 0.4], yticks=[-0.2, 0.2], over=0.03)
    a.segment((0, 0), (0.42, 0.42), color="muted", width=0.5, dash="dashed")
    a.segment((0, 0), (0.42, -0.42), color="muted", width=0.5, dash="dashed")
    a.view(-0.02, 0.47, -0.27, 0.29)
    a.curve(PTS, color="series1", width=0.9)
    zig = [(x, f(x)) for x in XK]
    a.path(zig, color="series2", width=0.5, dash="dashed")
    for p in zig:
        a.point(p, r=1.2, color="series2")
    a.label((XK[0], f(XK[0])), r"x_1", pos="below", size="scriptsize")
    a.label((XK[1], f(XK[1])), r"x_2", pos="above", size="scriptsize")
    a.label((0.25, 0.25), r"y = x", pos="below right", size="scriptsize", color="muted")
