"""N2, Chapter 12, fig:li-reversal.

The upper half of the unit circle run in two directions, in the rotation field F = (-y, x). (a) gamma(t) =
(cos t, sin t), 0 <= t <= pi, from (1, 0) to (-1, 0). (b) The reversed curve (-gamma)(t) = gamma(pi - t), from
(-1, 0) to (1, 0). At three points the velocity (shorter, ink) and the field (longer, accent colour) are drawn.

The method: F(gamma(t)) . gamma'(t) = 1 and F . (-gamma)'(t) = -1, so the line integrals are pi and -pi. The program
checks both by Simpson's rule.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

F = lambda p: np.array([-p[1], p[0]])
G = lambda t: np.array([math.cos(t), math.sin(t)])
DG = lambda t: np.array([-math.sin(t), math.cos(t)])
R = lambda t: G(math.pi - t)
DR = lambda t: -DG(math.pi - t)


def simpson(h, a, b, n=200):
    s = h(a) + h(b) + sum((4 if k % 2 else 2) * h(a + k * (b - a) / n) for k in range(1, n))
    return s * (b - a) / (3 * n)


assert abs(simpson(lambda t: F(G(t)) @ DG(t), 0, math.pi) - math.pi) < 1e-10
assert abs(simpson(lambda t: F(R(t)) @ DR(t), 0, math.pi) + math.pi) < 1e-10
ALT = ("Two panels with the upper half of the unit circle. (a) The arc runs counterclockwise from (1, 0) to (-1, 0); "
       "at three points the velocity and the field point the same way along the arc. (b) The same arc runs from "
       "(-1, 0) to (1, 0); the velocity now points against the field.")


@figure("n2-reversal", size=(FULL, 1.9), panels=2, alt=ALT)
def reversal(a, b):
    ts = np.linspace(0, math.pi, 121)
    for c, curve, vel, name in ((a, G, DG, r"\boldsymbol{\gamma}"), (b, R, DR, r"-\boldsymbol{\gamma}")):
        c.view(-1.7, 1.7, -0.35, 1.55)
        c.segment((-1.6, 0), (1.6, 0), color="light", width=0.4)
        c.curve([tuple(curve(t)) for t in ts])
        c.arrow(tuple(curve(1.15)), tuple(curve(1.25)), color="accent", width=1.2)
        for t in (0.5, math.pi / 2, math.pi - 0.5):
            p = curve(t)
            c.arrow(tuple(p), tuple(p + 0.45 * F(p)), color="accent", width=0.8)
            c.arrow(tuple(p), tuple(p + 0.28 * vel(t)), color="ink", width=0.8, dash="dashed" if c is b else "solid")
        c.point(tuple(curve(0)), r"\text{start}", pos="below", r=1.6)
        c.point(tuple(curve(math.pi)), r"\text{end}", pos="below", r=1.6)
        c.label(tuple(curve(2.3) * 1.05), name, pos="above left" if c is a else "above right", color="accent")
    a.caption = r"$\int_{\boldsymbol{\gamma}} \mathbf{F} \cdot d\mathbf{r} = \pi$"
    b.caption = r"$\int_{-\boldsymbol{\gamma}} \mathbf{F} \cdot d\mathbf{r} = -\pi$"
