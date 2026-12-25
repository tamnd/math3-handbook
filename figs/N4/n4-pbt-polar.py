"""N4, Chapter 12, fig:pbt-polar. The system x' = x(1 - r^2) - y, y' = y(1 - r^2) + x, that is r' = r(1 - r^2),
theta' = 1.

(a) Two orbits by rk4 from (0.08, 0) and (1.9, 0) over the time 10, with the unit circle. The program checks
r' = r(1 - r^2) at random points from the field, and that both orbits end within 1e-6 of the circle.
(b) The radius r(t) = (1 + (r0^-2 - 1) e^-2t)^-1/2 for r0 = 0.08, 0.3, 0.6, 1, 1.5, 2.2. The program checks the formula
against the radius of the rk4 solution to 1e-8 at t = 2.
"""

import math

import numpy as np
from n4kit import draw_orbit, frame
from phplkit import solve

from mhb.figlib import WIDE, figure, style


def polar(p):
    q = 1 - p[0] ** 2 - p[1] ** 2
    return np.array([p[0] * q - p[1], p[1] * q + p[0]])


def radius(r0, t):
    return (1 + (r0 ** -2 - 1) * math.exp(-2 * t)) ** -0.5


RNG = np.random.default_rng(3)
for p in RNG.uniform(-2, 2, (20, 2)):
    r = math.hypot(*p)
    assert abs((p @ polar(p)) / r - r * (1 - r * r)) < 1e-12
R0S = (0.08, 0.3, 0.6, 1.0, 1.5, 2.2)
for r0 in R0S:
    end = solve(polar, (r0, 0.0), 2.0, 2000)[-1]
    assert abs(math.hypot(*end) - radius(r0, 2.0)) < 1e-8
IN = solve(polar, (0.08, 0.0), 10.0, 4000)
OUT = solve(polar, (1.9, 0.0), 10.0, 4000)
for P in (IN, OUT):
    assert abs(math.hypot(*P[-1]) - 1) < 1e-6
BOX = (-2.0, 2.0, -2.0, 2.0)
TS = np.linspace(0, 3.5, 200)

ALT = ("Two panels. Left: the unit circle in accent, one grey orbit spiralling out to it from near the origin and "
       "one spiralling in from outside. Right: graphs of the radius against time; curves that start below 1 rise to "
       "the accent line at height 1, curves that start above fall to it, and one curve stays at 1.")


@figure("n4-pbt-polar", size=(WIDE, 2.4), panels=2, share=False, alt=ALT)
def polar_fig(a, b):
    frame(a, *BOX)
    a.caption = "orbits"
    draw_orbit(a, IN[::4], BOX, at=0.5, color="muted")
    draw_orbit(a, OUT[::4], BOX, at=0.08, color="muted")
    a.circle((0, 0), 1.0, color="accent", width=style.CURVE)
    a.point((0, 0), color="ink", r=2.0)
    a.label((BOX[1], 0), "x", pos="below left", size="footnotesize")
    a.label((0, BOX[3]), "y", pos="below right", size="footnotesize")

    b.caption = "the radius"
    b.view(-0.3, 3.8, -0.2, 2.5)
    b.axes(0, 3.7, 0, 2.4, xlabel="t", ylabel="r", xticks=[1, 2, 3], yticks=[1, 2], zero="0")
    b.segment((0, 1), (3.6, 1), color="muted", width=style.CONSTR, dash="dashed")
    for r0 in R0S:
        col = "accent" if r0 == 1.0 else "ink"
        b.path([(float(t), radius(r0, t)) for t in TS], color=col, width=style.CURVE if r0 == 1.0 else style.VECTOR)
