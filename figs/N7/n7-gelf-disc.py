"""N7, Chapter 11, fig:gelf-disc. The transform of x = e_1 + 0.4 e_2 in l^1(N) on the closed disc.

Left: the circles of the radii 1/4, 1/2, 3/4 and 1. Right: their images under w -> w + 0.4 w^2. Since
f(w_1) - f(w_2) = (w_1 - w_2)(1 + 0.4 (w_1 + w_2)) and |1 + 0.4 (w_1 + w_2)| >= 0.2 on the closed disc, the map is one
to one there, so the image of the disc is the region inside the image of the unit circle. That region is the spectrum
of x in l^1(N); only the outer curve is the spectrum in l^1(Z). On the circle |f(w)| = |1 + 0.4 w| >= 0.6. The
program checks the bound 0.6 and that the image curves of the four circles are nested and do not cross.
"""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure

A = 0.4
RADII = (0.25, 0.5, 0.75, 1.0)
U = np.linspace(0, 2 * math.pi, 361)


def f(w):
    return w + A * w * w


IMG = {r: [f(r * cmath.exp(1j * u)) for u in U] for r in RADII}
assert abs(min(abs(z) for z in IMG[1.0]) - 0.6) < 1e-9
_pts = [r * cmath.exp(1j * u) for r in np.linspace(0, 1, 21) for u in U[:-1:12]]
assert min(abs(1 + A * (p + q)) for p in _pts for q in _pts) >= 0.2 - 1e-12
for r0, r1 in zip(RADII, RADII[1:]):
    assert all(abs(f(r1 * cmath.exp(1j * u))) > abs(f(r0 * cmath.exp(1j * u))) for u in U)

ALT = ("Two panels in the complex plane. Left: four circles about 0 with the radii 1/4, 1/2, 3/4 and 1, inside the "
       "shaded closed disc. Right: their images under w + 0.4 w^2: four nested closed curves about 0, the outer one "
       "drawn thicker and in another colour, a bean shape with a dent on the left at -0.6, reaching from about -0.71 "
       "to 1.4, with the region inside it shaded. The origin is marked on both sides.")


@figure("n7-gelf-disc", size=(FULL, 2.2), panels=2, share=True, aspect="equal", alt=ALT)
def disc(left, right):
    left.view(-1.3, 1.3, -1.3, 1.3)
    right.view(-1.0, 1.6, -1.3, 1.3)
    disc_pts = [(math.cos(u), math.sin(u)) for u in U[:-1]]
    left.region(disc_pts, color="series1")
    outer = [(z.real, z.imag) for z in IMG[1.0]]
    right.region(outer[:-1], color="series1")
    for r in RADII:
        col, wid = ("series2", 1.1) if r == 1.0 else ("series1", 0.7)
        left.circle((0, 0), r, color=col, width=wid)
        right.path([(z.real, z.imag) for z in IMG[r]], color=col, width=wid)
    for cv in (left, right):
        cv.point((0, 0), r=1.4, color="ink")
    left.label((0, 0), "0", pos="below left", size="scriptsize")
    right.label((0, 0), "0", pos="below left", size="scriptsize")
    left.caption = r"$|w| \le 1$"
    right.caption = r"$w + 0.4 w^2$"
