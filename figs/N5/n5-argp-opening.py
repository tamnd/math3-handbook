"""N5, Chapter 7, fig:argp-opening.

The cubic p(z) = z^3 - z + 1/2 has its three zeros, -1.19 and 0.60 +- 0.25i, inside the circle |z| = 3/2. Panel (a):
the circle and the zeros. Panel (b): the image of the circle under p. As z runs once around the circle, p(z) runs
three times around 0, as the argument principle says. On the circle |z^3| = 3.375 and |-z + 1/2| <= 2, so the image
stays outside the disc of radius 1.375 about 0.

The method: the program finds the zeros with numpy, samples the image curve and adds the changes of its argument,
which come to 6 pi.
"""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure

R = 1.5
ZEROS = np.roots([1, 0, -1, 0.5])
assert all(abs(z) < R for z in ZEROS)
T = [2 * math.pi * k / 1200 for k in range(1201)]
IMG = [(lambda z: z ** 3 - z + 0.5)(R * cmath.exp(1j * t)) for t in T]
TURN = sum(cmath.phase(IMG[k + 1] / IMG[k]) for k in range(1200))
assert abs(TURN - 6 * math.pi) < 1e-9
assert min(abs(w) for w in IMG) > 1.375 - 1e-9
ALT = ("Two panels. On the left, a circle of radius 1.5 with three dots inside it: one on the negative real axis and "
       "a pair of conjugate points on the right. On the right, a closed curve that loops three times around the "
       "origin, with three lobes, never coming close to the origin.")


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("n5-argp-opening", size=(FULL, 2.4), panels=2, share=False, ratios=(1, 1.4), alt=ALT)
def opening(a, b):
    a.view(-1.85, 1.95, -1.8, 1.85)
    halo_axes(a, -1.7, 1.7, -1.7, 1.7, xlabel="x", ylabel="y", xticks=[], yticks=[])
    a.circle((0, 0), R, color="accent", width=1.0)
    for z in ZEROS:
        a.point((z.real, z.imag), color="ink", r=1.8)
    a.label((R * 0.71, R * 0.71), "|z| = 3/2", pos="above right", size="scriptsize")
    a.arrow((R, -0.05), (R, 0.25), color="accent")
    a.caption = "The zeros of $p$ inside the circle"
    b.view(-6.2, 6.2, -5.6, 5.6)
    halo_axes(b, -5.8, 5.8, -5.3, 5.3, xlabel="u", ylabel="v", xticks=[-4, 4], yticks=[-4, 4], over=0.3)
    b.curve([(w.real, w.imag) for w in IMG], color="accent", width=0.9)
    b.point((0, 0), color="ink", r=1.5)
    b.caption = "The image $p(|z| = 3/2)$ winds $3$ times about $0$"
