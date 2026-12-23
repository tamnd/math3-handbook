"""N13, Chapter 12, fig:hkk-opening. A unit needle in a disc, in an equilateral triangle of height 1 and in a deltoid.

The program checks the three areas and that each needle has the length 1.
"""

import cmath
import math

from mhb.figlib import FULL, figure

SIDE = 2 / math.sqrt(3)
TRI = [(-SIDE / 2, 0), (SIDE / 2, 0), (0, 1)]


def z(t):
    return 0.5 * cmath.exp(1j * t) + 0.25 * cmath.exp(-2j * t)


def area(p):
    return sum(a[0] * b[1] - a[1] * b[0] for a, b in zip(p, p[1:] + p[:1])) / 2


DELTOID = [(z(2 * math.pi * j / 720).real, z(2 * math.pi * j / 720).imag) for j in range(720)]
assert abs(math.pi / 4 - 0.785) < 5e-4
assert abs(area(TRI) - 0.577) < 5e-4 and abs(area(TRI) - 1 / math.sqrt(3)) < 1e-12
assert abs(area(DELTOID) - math.pi / 8) < 1e-4 and abs(math.pi / 8 - 0.393) < 5e-4


def tangent(t):
    a, b = z(-t / 2), z(-t / 2 + math.pi)
    assert abs(abs(a - b) - 1) < 1e-12
    return (a.real, a.imag), (b.real, b.imag)


ALT = ("Three shaded regions with several positions of a needle, one of them thick. Left: a disc, with needles through the center. "
       "Middle: a triangle, with needles from the left vertex. Right: a region with three cusps and hollow sides, with needles that "
       "touch the sides.")


@figure("n13-hkk-opening", size=(FULL * 0.95, 1.9), panels=3, share=True, alt=ALT)
def opening(disc, tri, delt):
    disc.path([(0.5 * math.cos(math.radians(a)), 0.5 * math.sin(math.radians(a))) for a in range(0, 360, 3)], color="muted",
              width=0.8, closed=True)
    disc.region([(0.5 * math.cos(math.radians(a)), 0.5 * math.sin(math.radians(a))) for a in range(0, 360, 3)], color="muted")
    for k in range(6):
        u = (0.5 * math.cos(math.radians(20 + 30 * k)), 0.5 * math.sin(math.radians(20 + 30 * k)))
        disc.segment((-u[0], -u[1]), u, color="accent", width=2.2 if k == 0 else 0.6)
    disc.caption = r"$\frac\pi4 = 0.785$"
    tri.region(TRI, color="muted", edge="muted")
    for k in range(5):
        a = math.radians(15 * k)
        q = (TRI[0][0] + math.cos(a), math.sin(a))
        tri.segment(TRI[0], q, color="accent", width=2.2 if k == 1 else 0.6)
    tri.caption = r"$\frac{1}{\sqrt3} = 0.577$"
    delt.region(DELTOID, color="muted", edge="muted")
    for k in range(9):
        p, q = tangent(2 * math.pi * k / 9 + 0.35)
        delt.segment(p, q, color="accent", width=2.2 if k == 0 else 0.6)
    delt.caption = r"$\frac\pi8 = 0.393$"
