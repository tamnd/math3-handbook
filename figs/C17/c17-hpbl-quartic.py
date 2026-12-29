"""C17, Chapter 10, fig:hpbl-quartic. The quartic x1^4 + x2^4 = 1 is not hyperbolic.

(a) The boundary r(theta) (cos theta, sin theta) with r(theta) = (cos^4 theta + sin^4 theta)^(-1/4), and the line
x2 = 0, which meets it only at (1, 0) and (-1, 0).
(b) The four roots 1, -1, i, -i of t^4 - 1 in the complex plane; the real ones are filled, the others hollow.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def radius(t):
    return (math.cos(t) ** 4 + math.sin(t) ** 4) ** -0.25


BOUNDARY = [(radius(t) * math.cos(t), radius(t) * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 241)[:-1]]
for x, y in BOUNDARY:
    assert abs(x ** 4 + y ** 4 - 1) < 1e-12
ROOTS = [1, -1, 1j, -1j]
for z in ROOTS:
    assert abs(z ** 4 - 1) < 1e-12

ALT = ("Two panels. Left: a shaded rounded square, the set where x1 to the fourth plus x2 to the fourth is at most "
       "1, and the horizontal axis, which meets its boundary in two marked points, 1 and minus 1. Right: the "
       "complex plane with the four roots of t to the fourth minus 1: filled dots at 1 and minus 1 on the real "
       "axis, hollow dots at i and minus i on the imaginary axis.")


@figure("c17-hpbl-quartic", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def quartic(a, b):
    a.view(-1.6, 1.6, -1.45, 1.55)
    a.region(BOUNDARY, color="accent", k=0.85, edge="accent", width=1.2)
    a.axes(-1.35, 1.35, -1.3, 1.3, xlabel="", ylabel="x_2", xticks=(), yticks=(), over=0.08)
    a.segment((-1.45, 0), (1.45, 0), color="ink", width=0.8)
    a.label((1.42, 0), "x_1", pos="above", gap=4)
    a.point((1, 0), "1", pos="below right", halo=True)
    a.point((-1, 0), "-1", pos="below left", halo=True)
    a.caption = r"$x_1^4 + x_2^4 \le 1$"

    b.view(-1.6, 1.6, -1.45, 1.55)
    b.axes(-1.35, 1.35, -1.3, 1.3, xlabel="", ylabel="\\operatorname{Im}", xticks=(),
           yticks=(), over=0.08)
    b.circle((0, 0), 1.0, color="muted", width=0.5, dash="dashed")
    b.label((1.42, 0), "\\operatorname{Re}", pos="above", gap=4)
    b.point((1, 0), "1", pos="below right")
    b.point((-1, 0), "-1", pos="below left")
    b.point((0, 1), "i", pos="above right", hollow=True)
    b.point((0, -1), "-i", pos="below right", hollow=True)
    b.caption = r"$t^4 - 1 = 0$"
