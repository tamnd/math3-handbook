"""N5, Chapter 10, fig:rmt-square-root.

The square root trick of prop:rmt-nonempty. Panel (a): the region U = {1/2 < |z| < 2, |arg z| < 5 pi/6}, which
misses 0 and is simply connected, with the point b = 1. Panel (b): the image V of U under the principal square root,
the region {1/sqrt 2 < |w| < sqrt 2, |arg w| < 5 pi/12}, and its reflection -V. The two do not meet, so V misses the
disc about -1 of radius rho = 1 - 1/sqrt 2, the distance from 1 to the boundary of V. Then z -> rho/(sqrt z + 1) maps
U into the unit disc.

The method: the program samples V and -V, checks that they do not meet and that the disc about -1 of radius rho lies
in -V.
"""

import cmath
import math

from mhb.figlib import FULL, figure

R0, R1, A = 0.5, 2.0, 5 * math.pi / 6
RHO = 1 - 1 / math.sqrt(2)
assert RHO < math.sqrt(2) - 1 and RHO < math.sin(5 * math.pi / 12)


def sector(r0, r1, a, rot=0.0):
    outer = [r1 * cmath.exp(1j * (rot - a + 2 * a * k / 120)) for k in range(121)]
    inner = [r0 * cmath.exp(1j * (rot + a - 2 * a * k / 120)) for k in range(121)]
    return [(z.real, z.imag) for z in outer + inner]


V = sector(math.sqrt(R0), math.sqrt(R1), A / 2)
MV = sector(math.sqrt(R0), math.sqrt(R1), A / 2, rot=math.pi)
for k in range(400):
    z = R0 + (R1 - R0) * (k % 20 + 0.5) / 20 * 1
    t = -A + 2 * A * (k // 20 + 0.5) / 20
    w = cmath.sqrt(z * cmath.exp(1j * t))
    assert w.real > 0 and abs(w + 1) >= RHO - 1e-12
    assert abs(RHO / (w + 1)) < 1
ALT = ("Two panels. On the left, a shaded ring around the origin with a gap on the negative real axis, so that it is "
       "shaped like a mirrored letter C, and the dot 1. On the right, a smaller curved region on the right of the "
       "origin, its mirror image on the left, lighter, and a dashed circle about -1 inside the mirror image.")


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("n5-rmt-square-root", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def square_root(a, b):
    a.view(-2.3, 2.3, -2.2, 2.2)
    halo_axes(a, -2.2, 2.2, -2.1, 2.1, xlabel="x", ylabel="y", xticks=[], yticks=[], over=0.2)
    a.region(sector(R0, R1, A), color="accent", edge="ink")
    a.point((1, 0), color="ink", r=1.5)
    a.label((1, 0), "b = 1", pos="below right", size="scriptsize")
    a.point((0, 0), color="ink", r=1.2)
    a.caption = "A region $U$ that misses $0$"
    b.view(-1.65, 1.65, -1.6, 1.6)
    halo_axes(b, -1.6, 1.6, -1.5, 1.5, xlabel="u", ylabel="v", xticks=[], yticks=[], over=0.2)
    b.region(V, color="accent", edge="ink")
    b.region(MV, color="muted", k=0.85, edge="muted")
    b.circle((-1, 0), RHO, color="ink", dash="dashed", width=0.7)
    b.point((1, 0), color="ink", r=1.5)
    b.point((-1, 0), color="ink", r=1.5)
    b.label((1, 0), "1", pos="below right", size="scriptsize")
    b.label((-1, 0), "-1", pos="below left", size="scriptsize", halo=True)  # inside the dashed circle
    b.label((1.12, 0.82), "V", pos="above right", size="scriptsize")
    b.label((-1.12, 0.82), "-V", pos="above left", size="scriptsize")
    b.caption = "$V = \\sqrt{U}$ misses the disc about $-1$"
