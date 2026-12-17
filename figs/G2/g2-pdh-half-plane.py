"""G2, Chapter 11, fig:pdh-half-plane. Lines of the disc and their images under the Cayley map.

psi(z) = i (1 + z)/(1 - z) maps the unit disc onto the upper half-plane, with psi(-1) = 0 and psi(1) = infinity, and
psi(e^{i a}) = -cot(a/2) for the other points of the circle. So the diameter from -1 to 1 (accent) goes to the
imaginary axis, the lines with the end 1 and the other end e^{+-i 120 deg} go to the vertical half-lines
Re w = -+1/sqrt 3, the diameter from -i to i goes to the semicircle |w| = 1, and the lines with the ends e^{i 45 deg},
e^{i 135 deg} and their mirror images go to semicircles over [-1 - sqrt 2, 1 - sqrt 2] and [sqrt 2 - 1, sqrt 2 + 1].
The program maps sample points of each line with hypkit.to_half and checks that they lie on the drawn image.
"""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure
from hypkit import disc_line, to_half, xy


def e(a):
    return cmath.exp(1j * math.radians(a))


S2 = math.sqrt(2)
# (the ends in the disc, the image: ("v", x) for a vertical half-line, ("c", centre, radius) for a semicircle)
LINES = [
    ((-1, 1), ("v", 0.0)),
    ((1, e(120)), ("v", -1 / math.sqrt(3))),
    ((1, e(240)), ("v", 1 / math.sqrt(3))),
    ((-1j, 1j), ("c", 0.0, 1.0)),
    ((e(45), e(135)), ("c", -S2, 1.0)),
    ((e(-45), e(-135)), ("c", S2, 1.0)),
]
for (a, b), im in LINES:
    for z in disc_line(a, b, 60)[1:-1]:
        w = to_half(z)
        assert w.imag > 0
        if im[0] == "v":
            assert abs(w.real - im[1]) < 1e-9
        else:
            assert abs(abs(w - im[1]) - im[2]) < 1e-9
assert abs(to_half(-1)) < 1e-12 and abs(to_half(e(120)) + 1 / math.tan(math.radians(60))) < 1e-12

H = 2.6
ALT = ("Two panels. Left: the unit disc with six lines: the horizontal diameter in colour, the vertical diameter, two "
       "arcs that end at the point 1, and two arcs near the top and the bottom. Right: the upper half-plane with their "
       "images: the imaginary axis in colour, two vertical half-lines, a semicircle of radius 1 about 0, and two "
       "semicircles to the left and the right of it.")


@figure("g2-pdh-half-plane", size=(FULL, 2.3), panels=2, share=False, ratios=(1, 1.6), alt=ALT)
def half_plane(a, b):
    a.circle((0, 0), 1.0, color="ink", width=0.9)
    for (p, q), im in LINES:
        pts = xy(disc_line(p, q))
        if im == ("v", 0.0):
            a.curve(pts, width=1.2)
        else:
            a.path(pts, color="ink", width=0.8)
    a.point((-1, 0), "-1", pos="left")
    a.point((1, 0), "1", pos="right")

    b.segment((-2.6, 0), (2.6, 0), color="ink", width=0.9)
    for _, im in LINES:
        if im[0] == "v":
            pts = [(im[1], 0), (im[1], H)]
            if im[1] == 0.0:
                b.curve(pts, width=1.2)
            else:
                b.path(pts, color="ink", width=0.8)
        else:
            b.arc((im[1], 0), im[2], 0, 180, color="ink", width=0.8)
    b.point((0, 0), "0", pos="below")
    b.label((1.0, 0), "1", pos="below")
    b.label((-1.0, 0), "-1", pos="below")
    b.label((0, H), r"\psi(1) = \infty", pos="right", size="footnotesize")
