"""G27, Chapter 3, fig:stch-z-sets. Two disjoint zero sets of (0, 1] whose closures in [0, 1] meet.

The program draws the graph of sin(1/t) on (0, 1], sampled with u = 1/t on a uniform grid of step 0.02 from 1 to 30,
and marks the points t = 1/(pi/2 + 2 pi n) of A (where the sine is 1) and t = 1/(3 pi/2 + 2 pi n) of B (where it is -1)
for n = 0, ..., 4. It checks that sin(1/t) is 1 on the marked points of A and -1 on those of B within 1e-12, that the
two lists are disjoint and lie in (0, 1], and that both come within 0.04 of 0. At the left it draws two disjoint
clouds for the parts of the closures of A and B in beta(0, 1] that lie in the remainder.
"""

import math

from mhb.figlib import FULL, figure

X0, W = 1.0, 6.0  # t in (0, 1] goes to x = X0 + W t

US = [1.0 + 0.02 * k for k in range(int((30.0 - 1.0) / 0.02) + 1)]
PTS = [(X0 + W / u, math.sin(u)) for u in US]
TA = [1.0 / (math.pi / 2 + 2 * math.pi * n) for n in range(5)]
TB = [1.0 / (3 * math.pi / 2 + 2 * math.pi * n) for n in range(5)]
assert all(abs(math.sin(1.0 / t) - 1.0) < 1e-12 for t in TA)
assert all(abs(math.sin(1.0 / t) + 1.0) < 1e-12 for t in TB)
assert not set(TA) & set(TB)
assert all(0.0 < t <= 1.0 for t in TA + TB)
assert min(TA) < 0.04 and min(TB) < 0.04

ALT = ("The graph of sine of 1 over t for t between 0 and 1, oscillating faster towards the left. Filled dots mark the "
       "tops of the waves, where the value is 1, and hollow dots mark the bottoms, where it is minus 1. Both rows of "
       "dots approach the point 0 of the axis. At the far left, apart from the graph, two small shaded ovals, one high "
       "and one low, stand for the two disjoint parts that the closures of the two rows add in the Stone-Čech "
       "compactification.")


def oval(c, y, color):
    pts = [(-0.3 + 0.16 * math.cos(a), y + 0.3 * math.sin(a)) for a in [2 * math.pi * k / 48 for k in range(48)]]
    c.region(pts, color=color, edge=color)


@figure("g27-stch-z-sets", size=(FULL * 0.9, 1.6), panels=1, alt=ALT)
def plot(c):
    c.segment((X0, 0.0), (X0 + W, 0.0), color="muted", width=0.5)
    c.point((X0, 0.0), r=1.6, color="muted", hollow=True)
    c.label((X0, 0.0), "0", pos="below", size="footnotesize")
    c.label((X0 + W, 0.0), "1", pos="below", size="footnotesize")
    c.curve(PTS, color="ink", width=0.5)
    for t in TA:
        c.point((X0 + W * t, 1.0), r=1.8, color="accent")
    for t in TB:
        c.point((X0 + W * t, -1.0), r=1.8, color="accent", hollow=True)
    c.label((X0 + W * TA[0], 1.0), "A", pos="above right", size="footnotesize")
    c.label((X0 + W * TB[0], -1.0), "B", pos="below right", size="footnotesize")
    oval(c, 0.75, "accent")
    oval(c, -0.75, "muted")
    c.label((-0.5, 0.75), r"\overline{A} \cap X^*", pos="left", size="footnotesize")
    c.label((-0.5, -0.75), r"\overline{B} \cap X^*", pos="left", size="footnotesize")
    c.view(-1.2, 7.4, -1.4, 1.4)
