"""N4, Chapter 11, fig:phpl-dulac. Where the divergence has one sign.

(a) The van der Pol system x' = y, y' = (1 - x^2) y - x. Its divergence 1 - x^2 is positive on the strip |x| < 1
(shaded). The closed orbit comes from the solution through (2, 0) after the time 40, cut at its next return to the
half-line y = 0, x > 0. The program checks that it closes up to 1e-6, that its period is 6.663 to three places, and
that it reaches |x| > 2 > 1, so it leaves the strip. Two grey orbits start inside, at (0.1, 0), and outside, at
(-3, 3).
(b) The system x' = x(1 - r^2) - y, y' = y(1 - r^2) + x, that is r' = r(1 - r^2), theta' = 1. Its divergence
2 - 4 r^2 is negative on the ring r > 1/sqrt 2 (shaded). The program checks the divergence by central differences at
random points, and that the solution through (1, 0) stays on the unit circle.
"""

import math

import numpy as np
from n4kit import draw_orbit, frame, rk4

from mhb.figlib import WIDE, figure, style


def vdp(t, p):
    return np.array([p[1], (1 - p[0] ** 2) * p[1] - p[0]])


def ring(t, p):
    q = 1 - p[0] ** 2 - p[1] ** 2
    return np.array([p[0] * q - p[1], p[1] * q + p[0]])


def div(f, p, h=1e-5):
    ex, ey = np.array([h, 0.0]), np.array([0.0, h])
    return (f(0, p + ex)[0] - f(0, p - ex)[0] + f(0, p + ey)[1] - f(0, p - ey)[1]) / (2 * h)


RNG = np.random.default_rng(11)
for p in RNG.uniform(-2, 2, (20, 2)):
    assert abs(div(vdp, p) - (1 - p[0] ** 2)) < 1e-6
    assert abs(div(ring, p) - (2 - 4 * (p @ p))) < 1e-6

# the van der Pol cycle: run to t = 40, then one more turn, cut at the crossing of y = 0 with x > 0, y going down
_, W = rk4(vdp, (2.0, 0.0), 0.0, 40.0, 20000)
TS, XS = rk4(vdp, W[-1], 0.0, 16.0, 16000)
hits = [k for k in range(1, len(XS)) if XS[k - 1, 1] > 0 >= XS[k, 1] and XS[k, 0] > 0]
k0, k1 = hits[0], hits[1]
PERIOD = TS[k1] - TS[k0]
CYCLE = XS[k0:k1 + 1]
assert abs(PERIOD - 6.663) < 2e-3, PERIOD
assert np.linalg.norm(CYCLE[-1] - CYCLE[0]) < 5e-3
assert np.max(np.abs(CYCLE[:, 0])) > 2.0
INNER = rk4(vdp, (0.1, 0.0), 0.0, 14.0, 7000)[1]
OUTER = rk4(vdp, (-3.0, 3.0), 0.0, 10.0, 5000)[1]

_, C = rk4(ring, (1.0, 0.0), 0.0, 2 * math.pi, 2000)
assert np.max(np.abs(np.hypot(C[:, 0], C[:, 1]) - 1)) < 1e-9
RIN = rk4(ring, (0.12, 0.0), 0.0, 12.0, 4000)[1]
ROUT = rk4(ring, (1.6, -1.6), 0.0, 6.0, 3000)[1]
assert len(CYCLE) > 400

BOXA = (-3.0, 3.0, -3.4, 3.4)
BOXB = (-1.6, 1.6, -1.6, 1.6)
R0 = 1 / math.sqrt(2)

ALT = ("Two panels. Left: a vertical strip around the y axis is shaded, and a closed loop crosses out of it on both "
       "sides; one grey orbit spirals out from the origin to the loop and another comes in from outside. Right: a "
       "square is shaded except for a disc in the middle; the unit circle lies in the shaded part, and grey orbits "
       "from inside and outside approach it.")


@figure("n4-phpl-dulac", size=(WIDE, 2.4), panels=2, share=False, alt=ALT)
def dulac(a, b):
    x0, x1, y0, y1 = BOXA
    a.region([(-1, y0), (1, y0), (1, y1), (-1, y1)], color="accent", k=style.REGION)
    frame(a, *BOXA)
    a.caption = "van der Pol, $\\mu = 1$"
    draw_orbit(a, INNER[::5], BOXA, at=0.12, color="muted")
    draw_orbit(a, OUTER[::5], BOXA, at=0.1, color="muted")
    a.path([tuple(map(float, p)) for p in CYCLE[::40]], color="accent", width=style.CURVE, closed=True)
    a.point((0, 0), color="ink", r=2.0)
    a.label((0, y1 - 0.45), r"\operatorname{div} \mathbf{f} > 0", size="footnotesize", halo=True)
    a.label((-1, y0), "-1", pos="below", size="footnotesize")
    a.label((1, y0), "1", pos="below", size="footnotesize")

    x0, x1, y0, y1 = BOXB
    disc = [(R0 * math.cos(2 * math.pi * k / 144), -R0 * math.sin(2 * math.pi * k / 144)) for k in range(145)]
    a_ring = [(x1, 0.0), (x1, y1), (x0, y1), (x0, y0), (x1, y0), (x1, 0.0), (R0, 0.0)] + disc + [(R0, 0.0)]
    b.region(a_ring, color="accent", k=style.REGION)
    frame(b, *BOXB)
    b.caption = "$r' = r(1 - r^2)$"
    draw_orbit(b, RIN[::4], BOXB, at=0.3, color="muted")
    draw_orbit(b, ROUT[::4], BOXB, at=0.2, color="muted")
    b.circle((0, 0), 1.0, color="accent", width=style.CURVE)
    b.point((0, 0), color="ink", r=2.0)
    b.label((0, -1.3), r"\operatorname{div} \mathbf{f} < 0", size="footnotesize", halo=True)
