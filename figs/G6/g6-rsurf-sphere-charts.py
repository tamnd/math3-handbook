"""G6, Chapter 1, fig:rsurf-sphere-charts. The two charts of the Riemann sphere and the transition w = 1/z.

(a) The unit sphere seen from the elevation EL, with the north pole infinity and the south pole 0. The point z of C
is the point of the sphere that projects to z from the north pole, so the equator is |z| = 1 and the circle |z| = 2
is the circle of latitude at height (4 - 1)/(4 + 1) = 3/5, in the accent colour. An arc on the left, which runs past
the south pole and stops short of the north pole, stands for the domain of the chart z; a wider arc on the right,
which runs past the north pole and stops short of the south pole, stands for the domain of the chart w.
(b) The z-plane and the w-plane, the w-plane drawn at twice the scale of the z-plane, with the circles |z| = 2,
|z| = 1 and their images |w| = 1/2, |w| = 1, an arrow on each accent circle, and the point 2i with its image -i/2.
The program checks that the projection sends |z| = 2 to height 3/5 and the equator to |z| = 1, and that w = 1/z
maps the circle z(t) = 2 e^{it} onto |w| = 1/2 with winding number -1 about 0, so it reverses the direction, and
maps the unit circle onto itself.
"""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure

EL = 14
AZ = -90


def sphere_point(z):
    """The point of the unit sphere that projects to z from the north pole (0, 0, 1)."""
    d = abs(z) ** 2 + 1
    return np.array([2 * z.real / d, 2 * z.imag / d, (abs(z) ** 2 - 1) / d])


assert abs(sphere_point(2.0 + 0j)[2] - 0.6) < 1e-12 and abs(sphere_point(1j)[2]) < 1e-12
T = np.linspace(0, 2 * math.pi, 721)
ZC = 2 * np.exp(1j * T)
WC = 1 / ZC
assert np.allclose(np.abs(WC), 0.5)
wind = np.sum(np.diff(np.unwrap(np.angle(WC)))) / (2 * math.pi)
assert abs(wind + 1) < 1e-9
assert np.allclose(np.abs(1 / np.exp(1j * T)), 1.0)
assert abs(1 / 2j - (-0.5j)) < 1e-12
assert all(abs(sphere_point(cmath.rect(2, t))[2] - 0.6) < 1e-12 for t in T[::60])

ALT = ("Two panels. (a) A sphere with the north pole marked infinity and the south pole marked 0, its equator, and "
       "an accent circle of latitude above the equator. An arc marked z on the left runs round past the south pole "
       "and stops a little short of the north pole. A wider arc marked w on the right runs round past the north pole "
       "and stops a little short of the south pole. (b) Two planes. In the z-plane, an accent circle of radius 2 "
       "with a counterclockwise arrow and a grey unit circle, and the point 2i. An arrow w = 1 over z goes to the w-plane, drawn at twice the scale, "
       "with a grey unit circle and an accent circle of radius one half with a clockwise arrow, and the point "
       "minus i over 2.")


def cam(p):
    """The page point of p seen from azimuth -90 (from the front, along +y) and the elevation EL."""
    e = math.radians(EL)
    return np.array([p[0], p[2] * math.cos(e) + p[1] * math.sin(e)])


def front(p):
    e = math.radians(EL)
    return -p[1] * math.cos(e) + p[2] * math.sin(e) >= 0


def latitude(c, h, color, width):
    rho = math.sqrt(1 - h * h)
    pts = [np.array([rho * math.cos(t), rho * math.sin(t), h]) for t in np.linspace(0, 2 * math.pi, 241)]
    run, state = [], None
    for p in pts:
        f = front(p)
        if state is not None and f != state:
            c.path(run + [cam(p)], color=color, width=width if state else width * 0.6,
                   dash="solid" if state else "dashed")
            run = []
        run.append(cam(p))
        state = f
    c.path(run, color=color, width=width if state else width * 0.6, dash="solid" if state else "dashed")


@figure("g6-rsurf-sphere-charts", size=(FULL * 0.9, 2.05), panels=2, ratios=(1.0, 2.3), share=False, alt=ALT)
def plot(a, b):
    a.circle((0, 0), 1.0, color="ink", width=0.8)
    latitude(a, 0.0, "muted", 0.7)
    latitude(a, 0.6, "accent", 1.1)
    N, S = cam((0, 0, 1)), cam((0, 0, -1))
    a.point(N, r=1.8)
    a.point(S, r=1.8)
    a.label(N, r"\infty", pos="above", size="footnotesize")
    a.label(S, "0", pos="above", size="footnotesize")
    RZ, RW = 1.18, 1.32
    a.arc((0, 0), RZ, 102, 300, color="ink", width=0.7)
    a.arc((0, 0), RW, -78, 120, color="ink", width=0.7)
    a.label((-RZ, 0), "z", pos="left", size="footnotesize")
    a.label((RW, 0), "w", pos="right", size="footnotesize")

    # (b): the z-plane round 0, and the w-plane round OW drawn at twice the scale
    OW, M = np.array([6.4, 0.0]), 2.0

    def W(w):
        return OW + M * np.array([w.real, w.imag])

    for o in (np.zeros(2), OW):
        b.path([o + (-2.45, 0), o + (2.45, 0)], color="light", width=0.4)
        b.path([o + (0, -2.45), o + (0, 2.45)], color="light", width=0.4)
    b.circle((0, 0), 1.0, color="muted", width=0.7)
    b.circle((0, 0), 2.0, color="accent", width=1.2)
    b.circle(OW, M * 1.0, color="muted", width=0.7)
    b.circle(OW, M * 0.5, color="accent", width=1.2)
    t0 = math.radians(40)
    b.arrow((2 * math.cos(t0), 2 * math.sin(t0)), (2 * math.cos(t0 + 0.12), 2 * math.sin(t0 + 0.12)),
            color="accent", width=1.2)
    b.arrow(W(1 / cmath.rect(2, t0)), W(1 / cmath.rect(2, t0 + 0.24)), color="accent", width=1.2)
    b.point((0, 2), "2i", pos="above left", r=1.6, size="footnotesize")
    b.point(W(-0.5j), "-i/2", pos="below right", r=1.6, size="footnotesize")
    b.label((2.0, 0), "2", pos="below right", size="footnotesize")
    b.label((1.0, 0), "1", pos="below right", size="footnotesize")
    b.label(W(1 + 0j), "1", pos="below right", size="footnotesize")
    b.label(W(0.5 + 0j), r"\tfrac12", pos="below right", size="footnotesize")
    b.label((-1.9, 1.9), "z", pos="center")
    b.label(OW + (-1.9, 1.9), "w", pos="center")
    b.arrow((2.55, 2.1), (3.85, 2.1), width=0.8, label="w = 1/z", pos="above", at=0.5)
