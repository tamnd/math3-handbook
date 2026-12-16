"""N5, Chapter 10, fig:rmt-square.

The Riemann map of the square Q = {|Re w| < 1/2, |Im w| < 1/2}. Its inverse is the Schwarz-Christoffel integral
G(z) = A int_0^z (1 + t^4)^{-1/2} dt with A = 1/(sqrt 2 K) and K = int_0^1 (1 - t^4)^{-1/2} dt
= Gamma(1/4)^2/(4 sqrt(2 pi)) = 1.31103. Panel (a): the circles |z| = 0.25, 0.5, 0.75, 0.9 and sixteen radii in the
disc. Panel (b): their images under G in the square. The radii to the points e^{i pi/4} i^k go to the diagonals and
end at the corners.

The method: the program sums the binomial series of (1 + t^4)^{-1/2} term by term, checks G(r e^{i pi/4}) -> (1 + i)/2
as r -> 1, and checks that the grid lands in the square.
"""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure

K = math.gamma(0.25) ** 2 / (4 * math.sqrt(2 * math.pi))
A = 1 / (math.sqrt(2) * K)
NT = 6000
COEF = np.empty(NT)
COEF[0] = 1.0
for k in range(1, NT):
    COEF[k] = COEF[k - 1] * (-(2 * k - 1) / (2 * k))
COEF = A * COEF / (4 * np.arange(NT) + 1)


def G(z):
    z = np.asarray(z, dtype=complex)
    q = z ** 4
    s = np.zeros_like(z)
    for c in COEF[::-1]:
        s = s * q + c
    return z * s


assert abs(G(0.99999 * cmath.exp(1j * math.pi / 4)) - (0.5 + 0.5j)) < 3e-3
assert abs(G(np.array([0.9999]))[0] - 0.5) < 1e-3
RADII = [0.25, 0.5, 0.75, 0.9]
CIRCLES = [G(r * np.exp(2j * np.pi * np.arange(241) / 240)) for r in RADII]
RAYS = [G(np.linspace(0, 0.9999, 300) * cmath.exp(2j * math.pi * m / 16)) for m in range(16)]
for c in CIRCLES + RAYS:
    assert np.all(np.abs(c.real) < 0.5 + 1e-3) and np.all(np.abs(c.imag) < 0.5 + 1e-3)
ALT = ("Two panels. On the left, the unit disc with four circles about the centre and sixteen radii. On the right, "
       "a square with the images: closed curves that are round near the centre and become square near the edge, "
       "and sixteen curves from the centre to the edge, four of them the diagonals to the corners.")


def pts(c):
    return [(z.real, z.imag) for z in c]


@figure("n5-rmt-square", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def square(a, b):
    a.view(-1.15, 1.15, -1.15, 1.15)
    a.region([(math.cos(t * math.pi / 90), math.sin(t * math.pi / 90)) for t in range(181)], color="accent",
             edge="ink")
    for r in RADII:
        a.circle((0, 0), r, color="accent", width=0.6)
    for m in range(16):
        t = 2 * math.pi * m / 16
        a.segment((0, 0), (math.cos(t), math.sin(t)), color="muted", width=0.4)
    a.caption = "The disc with a polar grid"
    b.view(-0.575, 0.575, -0.575, 0.575)
    b.region([(-0.5, -0.5), (0.5, -0.5), (0.5, 0.5), (-0.5, 0.5)], color="accent", edge="ink")
    for c in CIRCLES:
        b.curve(pts(c), color="accent", width=0.6)
    for c in RAYS:
        b.curve(pts(c), color="muted", width=0.4)
    b.caption = "Its image in the square"
