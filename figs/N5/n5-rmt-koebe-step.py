"""N5, Chapter 10, fig:rmt-koebe-step.

The step of prop:rmt-onto. Panel (a): the region W = D minus the segment [c, 1) with c = 1/2, which contains 0 and
misses c, and the circles |z| = 0.2, 0.4. Panel (b): the map phi_c(z) = (z - c)/(1 - c z) sends W onto D minus
[0, 1), and the square root with argument in (0, pi) sends that onto the upper half disc; the point 0 goes to
w = sqrt(-c) = i/sqrt 2. Panel (c): the automorphism phi_w moves w to 0. The composite psi maps W into D with
psi(0) = 0 and |psi'(0)| = (1 + c)/(2 sqrt c) = 1.06 > 1. The images of the two circles grow a little.

The method: the program maps the circles and the boundaries through the three steps and checks psi(0) = 0 and the
derivative by a difference quotient.
"""

import cmath
import math

from mhb.figlib import FULL, figure

C = 0.5
W = 1j * math.sqrt(C)


def phi(a, z):
    return (z - a) / (1 - a.conjugate() * z)


def root(z):
    t = cmath.phase(z) % (2 * math.pi)
    return math.sqrt(abs(z)) * cmath.exp(0.5j * t)


def step1(z):
    return root(phi(complex(C), z))


def psi(z):
    return phi(W, step1(z))


H = 1e-6
D = (psi(H) - psi(-H)) / (2 * H)
assert abs(psi(0)) < 1e-12 and abs(step1(0) - W) < 1e-12
assert abs(abs(D) - (1 + C) / (2 * math.sqrt(C))) < 1e-6
CIRC = [[r * cmath.exp(2j * math.pi * k / 360) for k in range(361)] for r in (0.2, 0.4)]
DISC = [(math.cos(t * math.pi / 90), math.sin(t * math.pi / 90)) for t in range(181)]
HALF = [(math.cos(t * math.pi / 90), math.sin(t * math.pi / 90)) for t in range(91)]
SEG = [phi(W, complex(x / 100, 0)) for x in range(-100, 101)]
ARC = [phi(W, cmath.exp(1j * math.pi * k / 180)) for k in range(181)]
REGION = [(z.real, z.imag) for z in ARC + SEG[::-1]]
assert all(abs(z) <= 1 + 1e-12 for z in SEG)
ALT = ("Three panels. On the left, the unit disc with a slit from one half to the circle along the positive real "
       "axis, and two small circles about the centre. In the middle, the upper half disc with two closed curves "
       "around the point w on the imaginary axis. On the right, the unit disc with a lens cut off at the bottom, and "
       "two closed curves about the centre, a little larger than the circles on the left.")


def pts(c):
    return [(z.real, z.imag) for z in c]


@figure("n5-rmt-koebe-step", size=(FULL, 1.9), panels=3, share=False, alt=ALT)
def koebe_step(a, b, c):
    for p in (a, b, c):
        p.view(-1.15, 1.15, -1.15, 1.15)
        p.circle((0, 0), 1, color="ink", width=0.5, dash="dashed")
    a.region(DISC, color="accent")
    a.segment((C, 0), (1, 0), color="ink", width=1.2)
    a.point((C, 0), color="ink", r=1.4)
    a.label((C, 0), "c", pos="below", size="scriptsize")
    a.point((0, 0), color="ink", r=1.2)
    for cc in CIRC:
        a.curve(pts(cc), color="accent", width=0.7)
    a.caption = "$W$ misses $c$"
    b.region(HALF, color="accent", edge="ink")
    for cc in CIRC:
        b.curve(pts([step1(z) for z in cc]), color="accent", width=0.7)
    b.point((W.real, W.imag), color="ink", r=1.4)
    b.label((W.real, W.imag), "w", pos="right", size="scriptsize", halo=True)  # on the small curve
    b.caption = "After $\\varphi_c$ and the root"
    c.region(REGION, color="accent", edge="ink")
    for cc in CIRC:
        c.curve(pts([psi(z) for z in cc]), color="accent", width=0.7)
    c.point((0, 0), color="ink", r=1.2)
    c.caption = "After $\\varphi_w$"
