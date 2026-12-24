"""N20, Chapter 3, fig:arco-multiplicity. The square of a complex number on the unit disc: two sectors with one image.

The program checks that z and -z have the same square, that the sectors from 25 to 65 degrees and from 205 to 245 degrees go
onto the sector from 50 to 130 degrees, and that the integral of the Jacobian 4 |z|^2 over the disc is 2 pi.
"""

import cmath
import math

from mhb.figlib import FULL, figure

A0, A1 = 25, 65
Z = 0.72 * cmath.exp(1j * math.radians(45))
assert cmath.isclose(Z ** 2, (-Z) ** 2) and math.isclose(math.degrees(cmath.phase(Z ** 2)), 90)
for t in range(A0, A1 + 1, 5):
    for turn in (0, 180):
        w = cmath.exp(1j * math.radians(t + turn)) ** 2
        assert 2 * A0 - 1e-9 <= math.degrees(cmath.phase(w)) <= 2 * A1 + 1e-9
N = 2000
assert math.isclose(sum(4 * r * r * 2 * math.pi * r / N for r in ((i + 0.5) / N for i in range(N))), 2 * math.pi, rel_tol=1e-6)
ALT = ("Two panels, each with the unit disc. (a) Two opposite sectors are shaded. The point z lies in the first one and the "
       "point -z in the second one. (b) One sector with twice the angle is shaded, with the point z squared in it.")


def sector(a0, a1):
    return [(0, 0)] + [(math.cos(math.radians(t)), math.sin(math.radians(t))) for t in range(a0, a1 + 1)]


@figure("n20-arco-multiplicity", size=(FULL * 0.95, 2.3), panels=2, alt=ALT)
def draw(one, two):
    for canvas in (one, two):
        canvas.circle((0, 0), 1, color="ink", width=0.8)
        canvas.segment((-1.12, 0), (1.12, 0), color="muted", width=0.4)
        canvas.segment((0, -1.12), (0, 1.12), color="muted", width=0.4)
    for turn, k in ((0, 0.6), (180, 0.8)):
        one.region(sector(A0 + turn, A1 + turn), color="accent", k=k, edge="ink", width=0.6)
    two.region(sector(2 * A0, 2 * A1), color="accent", k=0.6, edge="ink", width=0.6)
    one.point((Z.real, Z.imag), r=2)
    one.point((-Z.real, -Z.imag), r=2)
    one.label((Z.real, Z.imag), "z", pos="below left", gap=3)
    one.label((-Z.real, -Z.imag), "-z", pos="above right", gap=3)
    w = Z ** 2
    two.point((w.real, w.imag), r=2)
    two.label((w.real, w.imag), "z^2", pos="right", gap=4)
