"""N7, Chapter 5, fig:omap-blowup. Solutions of u + V(u^2) = -c x for c = 1, 2, 3.

A continuous solution is C^1 with u(0) = 0 and u' = -c - u^2, so u(x) = -sqrt(c) tan(sqrt(c) x). It goes to
-infinity at x = pi / (2 sqrt(c)). For c = 1 and c = 2 this point lies beyond 1, and for c = 3 it is about 0.907, so
the equation has no continuous solution on [0, 1]. The program checks the differential equation by central
differences and the place of the pole.
"""

import math

from mhb.figlib import figure


def u(c, x):
    r = math.sqrt(c)
    return -r * math.tan(r * x)


for c in (1, 2, 3):
    for i in range(1, 80):
        x = i / 100
        h = 1e-5
        du = (u(c, x + h) - u(c, x - h)) / (2 * h)
        assert abs(du - (-c - u(c, x) ** 2)) < 1e-4 * (1 + u(c, x) ** 2)
POLE = math.pi / (2 * math.sqrt(3))
assert abs(POLE - 0.9069) < 1e-4
assert math.pi / (2 * math.sqrt(2)) > 1

ALT = ("Graphs of three decreasing functions on the interval from 0 to 1, all starting at 0. The curves for c = 1 "
       "and c = 2 stay finite up to x = 1. The curve for c = 3 falls steeply and leaves the bottom of the picture "
       "before a dashed vertical line at x of about 0.907, where it goes to minus infinity.")


@figure("n7-omap-blowup", size=(2.8, 2.0), aspect="auto", alt=ALT)
def blowup(c):
    c.axes(0, 1.08, -10, 0.6, xlabel="x", ylabel="", xticks=(), yticks=[-10, -5], over=0.03, zero="")
    for t in (0.5, 1):
        c.segment((t, 0), (t, 0.15), color="ink", width=0.5)
        c.label((t, 0.15), f"{t:g}", pos="above", size="scriptsize", gap=1)
    for i, cc in enumerate((1, 2, 3)):
        x1 = 1.0 if cc < 3 else 0.86
        c.function(lambda x, cc=cc: u(cc, x), 0, x1, n=300, ymax=10, color=f"series{i + 1}", width=0.9)
    c.segment((POLE, -10), (POLE, 0), color="muted", width=0.6, dash="dashed")
    c.label((0.97, u(1, 0.97)), "c = 1", pos="below", size="scriptsize", color="series1", gap=3)
    c.label((1.0, u(2, 1.0) * 0.98), "c = 2", pos="left", size="scriptsize", color="series2", gap=3)
    c.label((0.8, u(3, 0.8)), "c = 3", pos="left", size="scriptsize", color="series3", gap=3)
    c.label((POLE, -3.6), r"x = \pi / (2 \sqrt3)", pos="right", size="scriptsize", color="muted", gap=2)
