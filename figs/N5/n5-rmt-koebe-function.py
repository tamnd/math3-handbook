"""N5, Chapter 10, fig:rmt-koebe-function.

The Koebe function k(z) = z/(1 - z)^2 maps the unit disc onto the plane minus the ray (-infinity, -1/4]. Panel (a):
the circles |z| = 0.2, 0.4, 0.6, 0.8 and twelve radii. Panel (b): their images, cut to the window [-1.5, 2.5] x
[-1.8, 1.8]. The circle |z| = r goes to a closed curve from k(-r) = -r/(1 + r)^2 to k(r) = r/(1 - r)^2, and the radii to
arcs that run out to infinity, except the radius to -1, which runs along the real axis to -1/4. The dashed circle has
radius 1/4, the radius of the largest disc about 0 in the image, as in the quarter theorem.

The method: the program samples k on the grid, checks that no image point lies on the ray and that |k(e^{it})| >= 1/4
on the circle, with equality at t = pi.
"""

import cmath
import math

from mhb.figlib import FULL, figure


def k(z):
    return z / (1 - z) ** 2


X0, X1, Y0, Y1 = -1.5, 2.5, -1.8, 1.8
RADII = [0.2, 0.4, 0.6, 0.8]
CIRCLES = [[k(r * cmath.exp(2j * math.pi * j / 720)) for j in range(721)] for r in RADII]
RAYS = [[k(0.999 * (j / 2000) * cmath.exp(2j * math.pi * m / 12)) for j in range(2001)] for m in range(12)]
for c in CIRCLES + RAYS:
    for w in c:
        assert not (w.real <= -0.25 - 1e-9 and abs(w.imag) < 1e-9)
for j in range(1, 720):
    t = 2 * math.pi * j / 720
    w = (-1 / (4 * math.sin(t / 2) ** 2))
    assert abs(k(cmath.exp(1j * t)) - w) < 1e-9 and w <= -0.25 + 1e-12


def clipped(c):
    out, cur = [], []
    for w in c:
        if X0 <= w.real <= X1 and Y0 <= w.imag <= Y1:
            cur.append((w.real, w.imag))
        elif cur:
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    return [p for p in out if len(p) > 1]


ALT = ("Two panels. On the left, the unit disc with four circles about the centre and twelve radii. On the right, "
       "the plane with a thick ray along the negative real axis from -1/4 to the left edge, nested closed curves "
       "around the origin that stretch far to the right, arcs that leave the origin and bend back to the ray or run "
       "out of the window, and a small dashed circle of radius 1/4 about the origin that touches the end of the ray.")


@figure("n5-rmt-koebe-function", size=(FULL, 2.4), panels=2, share=False, ratios=(1, 1.15), alt=ALT)
def koebe_function(a, b):
    a.view(-1.15, 1.15, -1.15, 1.15)
    a.region([(math.cos(t * math.pi / 90), math.sin(t * math.pi / 90)) for t in range(181)], color="accent",
             edge="ink")
    for r in RADII:
        a.circle((0, 0), r, color="accent", width=0.6)
    for m in range(12):
        t = 2 * math.pi * m / 12
        a.segment((0, 0), (math.cos(t), math.sin(t)), color="muted", width=0.4)
    a.caption = "The disc with a polar grid"
    b.view(X0 - 0.1, X1 + 0.1, Y0 - 0.1, Y1 + 0.1)
    b.region([(X0, Y0), (X1, Y0), (X1, Y1), (X0, Y1)], color="accent")
    for c in CIRCLES:
        for p in clipped(c):
            b.curve(p, color="accent", width=0.6)
    for c in RAYS:
        for p in clipped(c):
            b.curve(p, color="muted", width=0.4)
    b.segment((X0, 0), (-0.25, 0), color="ink", width=1.3)
    b.circle((0, 0), 0.25, color="ink", width=0.6, dash="dashed")
    b.label((-0.25, 0), "-1/4", pos="below left", size="scriptsize", halo=True)
    b.caption = "Its image under the Koebe function"
