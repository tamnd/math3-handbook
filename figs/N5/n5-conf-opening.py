"""N5, Chapter 9, fig:conf-opening.

Circles through -1 that contain 1, with centres 0.1 + 0.1i, 0.15 + 0.2i and 0.05 + 0.25i, and the unit circle. The
Joukowski map J(z) = z + 1/z takes the unit circle to [-2, 2] and the three circles to wing profiles with a sharp
edge at J(-1) = -2, since J'(-1) = 0.

The method: the program checks that each circle passes through -1 and contains 1, that J(-1) = -2 and J'(-1) = 0,
and that -2 is the leftmost point of each profile.
"""

import cmath
import math

from mhb.figlib import FULL, figure

CENTRES = [0.1 + 0.1j, 0.15 + 0.2j, 0.05 + 0.25j]
N = 720


def J(z):
    return z + 1 / z


def circle_pts(c):
    r = abs(-1 - c)
    return [c + r * cmath.exp(2j * math.pi * k / N) for k in range(N + 1)]


assert abs(J(-1) + 2) < 1e-15 and abs(1 - 1 / (-1) ** 2) < 1e-15
for c in CENTRES:
    r = abs(-1 - c)
    assert abs(1 - c) < r
    prof = [J(z) for z in circle_pts(c)]
    assert min(w.real for w in prof) > -2 - 1e-9
    assert abs(min(prof, key=lambda w: w.real) + 2) < 1e-3

ALT = ("Left: the unit circle, dashed, and three slightly larger circles that all pass through the point -1 and "
       "contain the point 1. Right: their images under z + 1/z, the segment from -2 to 2 and three wing profiles "
       "with a rounded front near 2 and a sharp edge at -2.")


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("n5-conf-opening", size=(FULL, 1.9), panels=2, share=False, aspect="equal", alt=ALT)
def opening(a, b):
    a.view(-1.6, 1.7, -1.35, 1.6)
    halo_axes(a, -1.4, 1.4, -1.25, 1.35, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=[], yticks=[],
           zero="")
    a.circle((0, 0), 1, color="muted", dash="dashed")
    for c in CENTRES:
        a.curve([(z.real, z.imag) for z in circle_pts(c)], color="accent")
    a.point((-1, 0), label="-1", pos="below left")
    a.point((1, 0), label="1", pos="above left")
    a.caption = "circles through $-1$"
    b.view(-2.6, 2.75, -0.5, 1.05)
    halo_axes(b, -2.4, 2.4, -0.35, 0.7, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=[-2, 2],
           yticks=[], zero="")
    b.segment((-2, 0), (2, 0), color="muted", dash="dashed")
    for c in CENTRES:
        b.curve([(J(z).real, J(z).imag) for z in circle_pts(c)], color="accent")
    b.point((-2, 0))
    b.caption = "their images under $J$"
