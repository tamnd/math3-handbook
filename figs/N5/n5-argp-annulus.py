"""N5, Chapter 7, fig:argp-annulus.

The five zeros of p(z) = z^5 + 3z + 1 and the two circles of the Rouche count. On |z| = 1, |3z| = 3 > 2 >=
|z^5 + 1|, so p has as many zeros in the unit disc as 3z, one. On |z| = 2, |z^5| = 32 > 7 >= |3z + 1|, so p has five
zeros in |z| < 2. So four zeros lie in the annulus 1 < |z| < 2. The zero in the disc is near -1/3; the others have
moduli 1.26 and 1.37.

The method: the program finds the zeros with numpy and checks the two inequalities on the circles and the counts.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

ZEROS = np.roots([1, 0, 0, 0, 3, 1])
assert sum(abs(z) < 1 for z in ZEROS) == 1 and sum(1 < abs(z) < 2 for z in ZEROS) == 4
TS = [2 * math.pi * k / 720 for k in range(720)]
assert all(abs(3 * np.exp(1j * t)) > abs(np.exp(5j * t) + 1) - 1e-12 for t in TS)
assert all(abs((2 * np.exp(1j * t)) ** 5) > abs(6 * np.exp(1j * t) + 1) for t in TS)
ANN = ([(2 * math.cos(t), 2 * math.sin(t)) for t in TS] + [(2, 0)]
       + [(math.cos(-t), math.sin(-t)) for t in TS] + [(1, 0)])
ALT = ("One panel. Two circles about the origin, of radii 1 and 2, with the ring between them shaded. One dot lies "
       "inside the small circle, on the negative real axis, and four dots lie in the ring, two on each side.")


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("n5-argp-annulus", size=(FULL * 0.45, 2.4), alt=ALT)
def annulus(c):
    c.view(-2.35, 2.6, -2.3, 2.35)
    c.region(ANN, color="accent")
    halo_axes(c, -2.2, 2.2, -2.2, 2.2, xlabel="x", ylabel="y", xticks=[1, 2], yticks=[], over=0.25)
    c.circle((0, 0), 1, color="accent", width=0.8)
    c.circle((0, 0), 2, color="accent", width=0.8)
    for z in ZEROS:
        c.point((z.real, z.imag), color="ink", r=1.8)
    c.label((ZEROS[-1].real, 0), "-0.33", pos="above", size="scriptsize")
