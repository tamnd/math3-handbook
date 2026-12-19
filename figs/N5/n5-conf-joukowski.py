"""N5, Chapter 9, fig:conf-joukowski.

(a) The circles |z| = 1.2, 1.5, 2 and the unit circle, with rays at the angles k pi/6. (b) Their images under
J(z) = z + 1/z: ellipses with the semi-axes 2.033, 2.167, 2.5 and 0.367, 0.833, 1.5, all with the foci +-2, the
segment [-2, 2] (thick) and arms of hyperbolas.

The method: the program checks the semi-axes r + 1/r and r - 1/r, checks that the image of each circle satisfies
|w - 2| + |w + 2| = 2(r + 1/r), and that the image of each ray satisfies |w - 2| - |w + 2| = const.
"""

import cmath
import math

from mhb.figlib import FULL, figure

RS = (1.2, 1.5, 2.0)
RMAX = 2.4
N = 360


def J(z):
    return z + 1 / z


assert [round(r + 1 / r, 3) for r in RS] == [2.033, 2.167, 2.5]
assert [round(r - 1 / r, 3) for r in RS] == [0.367, 0.833, 1.5]
for r in RS:
    for k in range(N):
        w = J(r * cmath.exp(2j * math.pi * k / N))
        assert abs(abs(w - 2) + abs(w + 2) - 2 * (r + 1 / r)) < 1e-9
RAYS = [[(1 + (RMAX - 1) * j / 80) * cmath.exp(1j * k * math.pi / 6) for j in range(81)] for k in range(12)]
for ray in RAYS:
    d = [abs(J(z) - 2) - abs(J(z) + 2) for z in ray]
    assert max(d) - min(d) < 1e-9
assert all(abs(J(cmath.exp(2j * math.pi * k / N)).imag) < 1e-12 for k in range(N))

ALT = ("Left: the unit circle, three larger circles around 0 and twelve rays from the unit circle outwards. Right: "
       "the segment from -2 to 2, three nested ellipses around it and twelve curves that leave the segment and "
       "spread outwards.")


@figure("n5-conf-joukowski", size=(FULL, 1.75), panels=2, share=False, aspect="equal", alt=ALT)
def joukowski(a, b):
    a.view(-2.5, 2.6, -2.5, 2.5)
    a.circle((0, 0), 1, color="ink", width=1.2)
    for r in RS:
        a.circle((0, 0), r, color="accent", width=0.8)
    for ray in RAYS:
        a.curve([(z.real, z.imag) for z in ray], color="muted", width=0.6)
    a.point((0, 0), label="0", pos="below right")
    a.caption = "circles and rays"
    b.view(-3.0, 3.1, -2.0, 2.0)
    b.segment((-2, 0), (2, 0), color="ink", width=1.6)
    for r in RS:
        pts = [J(r * cmath.exp(2j * math.pi * k / N)) for k in range(N + 1)]
        b.curve([(w.real, w.imag) for w in pts], color="accent", width=0.8)
    for ray in RAYS:
        b.curve([(J(z).real, J(z).imag) for z in ray], color="muted", width=0.6)
    b.point((-2, 0))
    b.point((2, 0))
    b.label((-2, 0), "-2", pos="below left", halo=True)  # the curves cross these labels
    b.label((2, 0), "2", pos="below right", halo=True)
    b.caption = "their images under $J$"
