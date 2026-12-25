"""N5, Chapter 10, fig:rmt-opening.

The slit disc U = D minus the segment (-1, 0] and its Riemann map f with f(1/2) = 0 and f'(1/2) > 0. The map is a
chain of explicit maps: u = i sqrt(z) sends U onto the upper half disc, v = ((1 + u)/(1 - u))^2 sends the half disc
onto the upper half plane, the Cayley transform C(v) = (v - i)/(v + i) sends the half plane onto the disc, and a disc
automorphism followed by a turn moves the image of 1/2 to 0 with a positive derivative. Panel (b): the circles
|w| = 0.25, 0.5, 0.75, 0.9 and sixteen radii in the disc. Panel (a): their images under the inverse map in U.

The method: the program inverts each step, checks f^{-1}(f(z)) = z on the grid and checks that the grid lands in U.
"""

import cmath
import math

from mhb.figlib import FULL, figure


def g(z):
    u = 1j * cmath.sqrt(z)
    v = ((1 + u) / (1 - u)) ** 2
    return (v - 1j) / (v + 1j)


A = 0.5
B = g(A)
H = 1e-6
TURN = cmath.exp(-1j * cmath.phase((g(A + H) - g(A - H)) / (2 * H)))


def f(z):
    return TURN * (g(z) - B) / (1 - B.conjugate() * g(z))


def finv(w):
    w = w / TURN
    zeta = (w + B) / (1 + B.conjugate() * w)
    v = 1j * (1 + zeta) / (1 - zeta)
    s = cmath.sqrt(v)
    u = (s - 1) / (s + 1)
    return -u * u


assert abs(f(A)) < 1e-12 and ((f(A + H) - f(A - H)) / (2 * H)).real > 0
RADII = [0.25, 0.5, 0.75, 0.9]
CIRCLES = [[finv(r * cmath.exp(2j * math.pi * k / 240)) for k in range(241)] for r in RADII]
RAYS = [[finv(0.995 * (j / 200) * cmath.exp(2j * math.pi * m / 16)) for j in range(201)] for m in range(16)]
for c in CIRCLES + RAYS:
    for z in c:
        assert abs(z) < 1 and not (z.real <= 0 and abs(z.imag) < 1e-9)
        assert abs(finv(f(z)) - z) < 1e-9
ALT = ("Two panels. On the left, the unit disc with a slit along the negative real radius, filled with a curved grid "
       "of closed curves around the point one half and of arcs that leave it; the curves crowd near the end of the "
       "slit at 0 and near the right side of the circle. On the right, the unit disc with four circles about the "
       "centre and sixteen radii.")


def pts(c):
    return [(z.real, z.imag) for z in c]


@figure("n5-rmt-opening", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def opening(a, b):
    for c in (a, b):
        c.view(-1.2, 1.2, -1.2, 1.2)
        c.region([(math.cos(t * math.pi / 90), math.sin(t * math.pi / 90)) for t in range(181)], color="accent")
        c.circle((0, 0), 1, color="ink", width=0.7)
    a.segment((-1, 0), (0, 0), color="ink", width=1.2)
    for c in CIRCLES:
        a.curve(pts(c), color="accent", width=0.6)
    for c in RAYS:
        a.curve(pts(c), color="muted", width=0.4)
    a.point((A, 0), color="ink", r=1.5)
    a.label((A, 0), "1/2", pos="below right", size="scriptsize", halo=True)
    a.caption = "The slit disc $U$ and the preimage of the grid"
    for r in RADII:
        b.circle((0, 0), r, color="accent", width=0.6)
    for m in range(16):
        t = 2 * math.pi * m / 16
        b.segment((0, 0), (math.cos(t), math.sin(t)), color="muted", width=0.4)
    b.point((0, 0), color="ink", r=1.5)
    b.caption = "The disc with a polar grid"
