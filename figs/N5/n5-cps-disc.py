"""N5, Chapter 2, fig:cps-disc.

The disc of convergence of the series of 1/(1 + z^2) = sum (-1)^n z^{2n} about 0. Its radius is 1, the distance
from 0 to the points i and -i where the function is not defined. The real interval (-1, 1) is the part of the disc
on the real axis.

The method: the program checks that |a_m|^{1/m} = 1 for the nonzero coefficients, and that the poles have modulus 1.
"""

import math

from mhb.figlib import HALF, figure

COEF = {2 * n: (-1) ** n for n in range(200)}
assert all(abs(abs(c) ** (1 / m) - 1) < 1e-12 for m, c in COEF.items() if m > 0)
POLES = (1j, -1j)
assert all(abs(abs(p) - 1) < 1e-15 for p in POLES)
RADIUS = 1.0
ALT = ("A shaded unit disc about 0 with its boundary circle. Hollow points at i and -i on the circle mark where "
       "1/(1 + z^2) is not defined. The interval from -1 to 1 on the real axis is drawn thick.")


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("n5-cps-disc", size=(HALF, 2.0), aspect="equal", alt=ALT)
def disc(a):
    a.view(-1.6, 1.6, -1.45, 1.45)
    halo_axes(a, -1.5, 1.5, -1.35, 1.35, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=[-1, 1],
           yticks=[])
    pts = [(RADIUS * math.cos(2 * math.pi * i / 144), RADIUS * math.sin(2 * math.pi * i / 144)) for i in range(144)]
    a.region(pts, color="accent", edge="accent")
    a.segment((-1, 0), (1, 0), color="accent", width=1.6)
    for p, pos in zip(POLES, ("above right", "below right")):
        a.point((p.real, p.imag), label="i" if p.imag > 0 else "-i", pos=pos, hollow=True)
