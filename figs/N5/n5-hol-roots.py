"""N5, Chapter 1, fig:hol-roots.

The five fifth roots of w = 1 + i. They lie on the circle of radius |w|^(1/5) = 2^(1/10) = 1.072 at the angles
pi/20 + 2 pi k/5, k = 0, ..., 4, and form a regular pentagon. The number w itself lies at the angle pi/4, five times
the angle pi/20 of the first root.

The method: the program computes the roots, checks that their fifth powers are w, and checks the radius and the
angles.
"""

import cmath
import math

from mhb.figlib import FULL, figure

W = 1 + 1j
R = abs(W) ** 0.2
ROOTS = [R * cmath.exp(1j * (math.pi / 20 + 2 * math.pi * k / 5)) for k in range(5)]
assert round(R, 3) == 1.072
assert all(abs(z ** 5 - W) < 1e-12 for z in ROOTS)
assert abs(cmath.phase(ROOTS[0]) - math.pi / 20) < 1e-12
ALT = ("The complex plane with a circle of radius about 1.07 about 0. Five points on the circle form a regular "
       "pentagon; the first lies just above the positive real axis. The point 1 + i lies outside the circle, on the "
       "line at 45 degrees.")


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("n5-hol-roots", size=(FULL * 0.4, 2.2), alt=ALT)
def roots(c):
    c.view(-1.45, 1.6, -1.35, 1.6)
    halo_axes(c, -1.3, 1.5, -1.25, 1.5, xlabel="x", ylabel="y", xticks=[1], yticks=[1])
    c.circle((0, 0), R, color="muted", width=0.5)
    c.polygon([(z.real, z.imag) for z in ROOTS], color="accent", width=0.8)
    for k, z in enumerate(ROOTS):
        c.point((z.real, z.imag), color="accent")
        c.label((z.real, z.imag), f"z_{k}", pos="above right" if k < 2 else "left" if k < 4 else "below right",
                size="scriptsize")
    c.point((1, 1), label="1 + i", pos="right")
