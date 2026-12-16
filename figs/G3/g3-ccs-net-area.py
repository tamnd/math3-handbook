"""G3, Chapter 12, fig:ccs-net-area.

The area A(L) = pi - 8 arctan e^(-L) + 4 arctan e^(-2L) of the square [-L, 0]^2 of the net of the kink
theta = 4 arctan e^(u + v) (ex:ccs-kink), and the area 2 pi (cosh r - 1) of a hyperbolic disc of radius r, for L and r
from 0 to 4, with the levels pi and 2 pi.

The method: the program checks A(L) against the sum of prop:ccs-net-area for the kink, and against the integral of
sin theta over the square by the midpoint rule. It checks that A < pi, and that the disc area passes 2 pi at
r = arcosh 2, which rounds to 1.32.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def kink(u, v):
    return 4 * math.atan(math.exp(u + v))


def net_area(L):
    return math.pi - 8 * math.atan(math.exp(-L)) + 4 * math.atan(math.exp(-2 * L))


def disc(r):
    return 2 * math.pi * (math.cosh(r) - 1)


for L in (0.5, 1.0, 2.0, 3.5):
    s = kink(0, 0) - kink(-L, 0) - kink(0, -L) + kink(-L, -L)
    assert abs(s - net_area(L)) < 1e-12
    n = 400
    m = (np.arange(n) + 0.5) * L / n - L
    U, V = np.meshgrid(m, m)
    th = 4 * np.arctan(np.exp(U + V))
    assert abs(np.sin(th).sum() * (L / n) ** 2 - net_area(L)) < 1e-4
    assert net_area(L) < math.pi
R2 = math.acosh(2)
assert abs(disc(R2) - 2 * math.pi) < 1e-12 and round(R2, 2) == 1.32
XMAX, YMAX = 4.0, 7.5
LS = np.linspace(0, XMAX, 201)
RS = np.linspace(0, math.acosh(YMAX / (2 * math.pi) + 1), 201)
ALT = ("A graph with two curves against a length from 0 to 4. The area of the square of the net rises from 0 and "
       "levels off below the horizontal line at height pi. The area of the hyperbolic disc rises faster and faster and "
       "crosses the horizontal line at height 2 pi near the length 1.32.")


@figure("g3-ccs-net-area", size=(FULL * 0.8, 2.2), alt=ALT)
def net_area_fig(a):
    a.aspect = "auto"
    a.axes(0, XMAX, 0, YMAX, xlabel="L,\\ r", ylabel="A", xticks=[1, 2, 3, 4], yticks=[math.pi, 2 * math.pi],
           yticklabels=[r"\pi", r"2\pi"])
    for y in (math.pi, 2 * math.pi):
        a.path([(0, y), (XMAX, y)], color="muted", width=0.4, dash="dashed")
    a.path([(L, net_area(L)) for L in LS], color="accent", width=1.1)
    a.path([(r, disc(r)) for r in RS], color="ink", width=1.1)
    a.path([(R2, 0), (R2, 2 * math.pi)], color="muted", width=0.3, dash="dotted")
    a.point((R2, 2 * math.pi), r=1.4)
    a.label((XMAX, net_area(XMAX)), r"\text{net}", pos="below left", color="accent", size="footnotesize")
    a.label((RS[-1], disc(RS[-1])), r"\text{disc}", pos="right", size="footnotesize")
