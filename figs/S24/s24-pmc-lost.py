"""S24, Chapter 6, fig:pmc-lost (02-pmc-eliminate.md).

Eliminating the parameter can forget where the curve stops. (a) x = sin^2 t, y = cos^2 t gives x + y = 1, but the
point only moves back and forth on the segment from (0, 1) to (1, 0). (b) x = t^2, y = t^4 gives y = x^2, but only
the right half, x >= 0.
"""
import math

from mhb.figlib import WIDE, figure

for t in (0.3, 1.0, 2.5):
    assert abs(math.sin(t) ** 2 + math.cos(t) ** 2 - 1) < 1e-12

ALT = ("Two panels. Panel a: the dashed line x + y = 1 across the axes, with the thick segment from (0, 1) to (1, 0) "
       "on it, marked with a double arrow. Panel b: the dashed parabola y = x squared, with its right half thick.")


@figure("s24-pmc-lost", size=(WIDE, 1.9), panels=2, aspect="equal", alt=ALT)
def lost(a, b):
    a.axes(-1.2, 2.2, -1.2, 2.2, xticks=[1], yticks=[1], xticklabels=[""], yticklabels=[""])
    a.label((0, 1), "1", pos="above right", size="footnotesize")   # off the dashed line
    a.label((1, 0), "1", pos="below left", size="footnotesize")
    a.segment((-1.1, 2.1), (2.1, -1.1), color="muted", dash="dashed")
    a.segment((0, 1), (1, 0), color="accent", width=2.2)
    a.point((0, 1), color="accent")
    a.point((1, 0), color="accent")
    a.caption = r"$x = \sin^2 t,\ y = \cos^2 t$"
    b.axes(-1.7, 1.7, -0.3, 2.6, xticks=[-1, 1], yticks=[1, 2])
    b.function(lambda x: x * x, -1.6, 1.6, ymax=2.6, color="muted", dash="dashed", width=0.8)
    b.function(lambda x: x * x, 0, 1.6, ymax=2.6, width=2.2)
    b.point((0, 0), color="accent")
    b.caption = r"$x = t^2,\ y = t^4$"
