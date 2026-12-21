"""G6, Chapter 1, fig:rsurf-local-form. The map w = z^3 near a point of ramification index 3.

(a) The unit z-disc cut by the rays at the angles 0, 2 pi/3 and 4 pi/3 into three sectors in three tints. Each open
sector goes onto the unit w-disc minus the ray [0, 1). The three dots are the cube roots of w0 = 0.5i, and the circle
|z| = RZ carries an arrow. (b) The unit w-disc with the ray [0, 1) dashed, the point w0, and the circle |w| = RZ^3,
the image of the circle of (a), marked as run three times. The program checks that the three dots cube to 0.5i, that
they lie one in each sector, that z -> z^3 maps each sector one to one onto the disc minus the ray (the argument is
multiplied by 3 and the modulus is cubed), and that the image of the circle |z| = RZ has winding number 3 about 0.
"""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure

W0 = 0.5j
ROOTS = [abs(W0) ** (1 / 3) * cmath.exp(1j * (math.pi / 2 + 2 * math.pi * k) / 3) for k in range(3)]
for z in ROOTS:
    assert abs(z ** 3 - W0) < 1e-12
SECT = [int((cmath.phase(z) % (2 * math.pi)) // (2 * math.pi / 3)) for z in ROOTS]
assert sorted(SECT) == [0, 1, 2]
for k in range(3):
    for th in np.linspace(2 * math.pi * k / 3 + 1e-3, 2 * math.pi * (k + 1) / 3 - 1e-3, 50):
        w = cmath.exp(3j * th) * 0.7 ** 3
        assert abs(w - (0.7 * cmath.exp(1j * th)) ** 3) < 1e-12
        assert 1e-3 < (3 * th - 2 * math.pi * k) < 2 * math.pi - 1e-3    # misses the ray arg w = 0
RZ = 0.56
T = np.linspace(0, 2 * math.pi, 1441)
IMG = (RZ * np.exp(1j * T)) ** 3
assert abs(np.sum(np.diff(np.unwrap(np.angle(IMG)))) / (2 * math.pi) - 3) < 1e-9
assert abs(abs(W0) - RZ ** 3) > 0.25      # the image circle stays clear of w0

ALT = ("Two discs. (a) The z-disc, cut by three rays from the centre into three sectors of one third of a turn "
       "each, in three tints. A dot lies in each sector, the three cube roots of w 0. A small circle about the "
       "centre carries an arrow. (b) The w-disc, with a dashed ray from the centre to the right edge, the point "
       "w 0 above the centre, and a smaller circle about the centre marked three times.")

TINTS = [0.88, 0.74, 0.6]


def sector(k, n=60):
    t = np.linspace(2 * math.pi * k / 3, 2 * math.pi * (k + 1) / 3, n)
    return [(0.0, 0.0)] + [(math.cos(s), math.sin(s)) for s in t]


@figure("g6-rsurf-local-form", size=(FULL * 0.9, 2.15), panels=2, alt=ALT)
def plot(a, b):
    for k in range(3):
        a.region(sector(k), color="accent", k=TINTS[k])
        a.segment((0, 0), (math.cos(2 * math.pi * k / 3), math.sin(2 * math.pi * k / 3)), color="ink", width=0.6)
    a.circle((0, 0), 1.0, color="ink", width=0.8)
    a.circle((0, 0), RZ, color="ink", width=0.7)
    t0 = math.radians(78)
    a.arrow((RZ * math.cos(t0), RZ * math.sin(t0)), (RZ * math.cos(t0 + 0.14), RZ * math.sin(t0 + 0.14)), width=0.7)
    for z in ROOTS:
        a.point((z.real, z.imag), r=1.8, color="ink")
    a.label((-0.98, 0.98), "z", pos="center")

    b.region([(math.cos(s), math.sin(s)) for s in np.linspace(0, 2 * math.pi, 145)], color="accent", k=0.88)
    b.circle((0, 0), 1.0, color="ink", width=0.8)
    b.segment((0, 0), (1, 0), color="ink", width=0.9, dash="dashed")
    rw = RZ ** 3
    b.circle((0, 0), rw, color="ink", width=0.7)
    t1 = math.radians(60)
    b.arrow((rw * math.cos(t1), rw * math.sin(t1)), (rw * math.cos(t1 + 0.5), rw * math.sin(t1 + 0.5)), width=0.7)
    b.label((rw * math.cos(math.radians(-130)), rw * math.sin(math.radians(-130))), r"3 \times", pos="below left",
            size="footnotesize")
    b.point((0, W0.imag), "w_0", pos="above right", r=1.8)
    b.point((0, 0), r=1.2)
    b.label((-0.98, 0.98), "w = z^3", pos="center")
