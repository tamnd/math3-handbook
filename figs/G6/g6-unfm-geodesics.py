"""G6, Chapter 9, fig:unfm-geodesics. Geodesics of the disc and of the upper half-plane.

(a) The geodesics through a = 0.45 + 0.2i are the images of the diameters under the automorphism w -> (w + a)/(1 + conj(a) w).
Five of them are drawn, one is the diameter through a. The dashed one has the ends e^(i t) for t = arg a + 64 and arg a + 140
degrees. The program checks that each curve lies on a circle that meets the unit circle at right angles, |c|^2 = 1 + r^2, or
on a line through 0, and that the dashed curve does not meet the diameter through a.
(b) Half circles with centres on the real line, and vertical half lines, in the window |x| <= 2.6, 0 <= y <= 2.
"""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure

A = 0.45 + 0.2j
PHI = cmath.phase(A)


def through(a, t):
    u = cmath.exp(1j * t)
    return [(r * u + a) / (1 + a.conjugate() * r * u) for r in np.linspace(-1, 1, 161)]


def ends(s, t):
    """The geodesic with the ends e^(is) and e^(it): the centre and the radius of its circle, and points on the arc."""
    m, h = (s + t) / 2, (t - s) / 2
    c, r = cmath.exp(1j * m) / math.cos(h), math.tan(h)
    al = math.pi / 2 - h
    base = m + math.pi
    return c, r, [c + r * cmath.exp(1j * (base + x)) for x in np.linspace(-al, al, 81)]


def circle3(p, q, r):
    """The centre of the circle through three points, or None for a line."""
    M = np.array([[2 * (q - p).real, 2 * (q - p).imag], [2 * (r - p).real, 2 * (r - p).imag]])
    if abs(np.linalg.det(M)) < 1e-9:
        return None
    x = np.linalg.solve(M, [abs(q) ** 2 - abs(p) ** 2, abs(r) ** 2 - abs(p) ** 2])
    return complex(*x)


CURVES = [through(A, PHI + k * math.pi / 5) for k in range(5)]
for k, q in enumerate(CURVES):
    assert abs(abs(q[0]) - 1) < 1e-12 and abs(abs(q[-1]) - 1) < 1e-12 and min(abs(z - A) for z in q) < 1e-12
    c = circle3(q[0], q[80], q[-1])
    if k == 0:
        assert c is None and all(abs((z * cmath.exp(-1j * PHI)).imag) < 1e-12 for z in q)
    else:
        r = abs(q[0] - c)
        assert abs(abs(c) ** 2 - 1 - r * r) < 1e-9 and all(abs(abs(z - c) - r) < 1e-9 for z in q)
C, R, DASH = ends(PHI + math.radians(64), PHI + math.radians(140))
assert abs(abs(C) ** 2 - 1 - R * R) < 1e-12 and all(abs(z) <= 1 + 1e-12 for z in DASH)
assert all((z * cmath.exp(-1j * PHI)).imag > 0.2 for z in DASH)

ALT = ("Two panels. (a) The unit disc. Five solid curves pass through a point a on the right. One is a diameter, the "
       "others are circular arcs that meet the unit circle at right angles. A dashed arc cuts off a part of the disc "
       "at the upper left. (b) The upper half-plane over the real line, with half circles of several sizes standing "
       "on the line and two vertical half lines.")


def xy(z):
    return (z.real, z.imag)


@figure("g6-unfm-geodesics", size=(FULL * 0.9, 2.1), panels=2, ratios=(1.0, 1.35), share=False, alt=ALT)
def plot(a, b):
    a.circle((0, 0), 1, color="ink", width=1.0)
    for q in CURVES:
        a.path([xy(z) for z in q], color="series1", width=0.9)
    a.path([xy(z) for z in DASH], color="series2", width=1.0, dash="dashed")
    a.point(xy(A), r=1.8)
    a.label(xy(A), "a", pos=PHI * 180 / math.pi + 204, size="footnotesize", gap=9)
    b.view(-2.6, 2.6, -0.35, 2)
    for x, r in ((-1.2, 1.2), (-1.2, 0.6), (0.4, 1.5), (1.4, 0.7)):
        b.arc((x, 0), r, 0, 180, color="series1", width=0.9)
    for x in (-0.3, 2.2):
        b.segment((x, 0), (x, 2), color="series1", width=0.9)
    b.segment((-2.6, 0), (2.6, 0), color="ink", width=1.0)
    b.label((-2.5, 0), r"\mathbb{R}", pos="below", size="footnotesize")
    b.label((-2.3, 1.75), "H", pos="center", size="footnotesize")
