"""S24, Chapter 12, fig:rfc-crossings (02-rfc-equations.md).

Three equations that algebra cannot solve, each read as the crossing of two graphs. (a) cos x = x: one crossing, at
0.739. (b) 2^x = x + 2: two crossings, at -1.690 and at 2. (c) x e^x = 1, or e^x = 1/x: one crossing, at 0.567.
"""
import math

from mhb.figlib import FULL, figure

R1, R2, R3 = 0.7390851332, -1.6900930676, 0.5671432904
assert abs(math.cos(R1) - R1) < 1e-9 and abs(2 ** R2 - R2 - 2) < 1e-9 and abs(R3 * math.exp(R3) - 1) < 1e-9
assert 2 ** 2 == 2 + 2

ALT = ("Three panels. Panel a: the wave y = cos x and the line y = x for x from -1 to 2; they cross once, at about "
       "x = 0.74. Panel b: the rising curve y = 2 to the x and the line y = x + 2 for x from -3 to 2.6; they cross "
       "twice, at about x = -1.69 and at x = 2. Panel c: the curve y = e to the x and the branch of y = 1/x for "
       "positive x; they cross once, at about x = 0.57.")


@figure("s24-rfc-crossings", size=(FULL, 1.9), panels=3, aspect="auto", share=False, alt=ALT)
def crossings(a, b, c):
    a.axes(-1, 2, -1, 1.6, xticks=[-1, 1], yticks=[-1], over=0.2, zero="")
    a.function(math.cos, -1, 2, color="accent")
    a.segment((-1, -1), (1.6, 1.6), color="ink")
    a.point((R1, R1), color="accent", r=1.6)
    a.caption = r"$\cos x = x$"
    b.axes(-3, 2.6, -1, 5.2, xticks=[-2, -1, 1, 2], yticks=[2, 4], over=0.3, zero="", yticklabels=["", "4"])
    b.label((0, 2), "2", pos="above left", size="footnotesize", gap=2.6)   # the line crosses the axis at 2
    b.function(lambda x: 2 ** x, -3, 2.4, color="accent")
    b.segment((-3, -1), (2.6, 4.6), color="ink")
    b.point((R2, 2 ** R2), color="accent", r=1.6)
    b.point((2, 4), color="accent", r=1.6)
    b.caption = r"$2^x = x + 2$"
    c.axes(-0.2, 2, 0, 4.2, xticks=[1, 2], yticks=[1, 2, 3], over=0.2, yticklabels=["", "2", "3"])
    c.label((0, 1), "1", pos="below right", size="footnotesize", gap=2.6)   # e^x crosses the axis at 1
    c.function(math.exp, -0.2, math.log(4.2), color="accent")
    c.function(lambda x: 1 / x, 1 / 4.2, 2, color="ink")
    c.point((R3, 1 / R3), color="accent", r=1.6)
    c.caption = r"$e^x = \frac{1}{x}$"
