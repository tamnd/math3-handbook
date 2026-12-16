"""N5, Chapter 7, fig:argp-local-form.

Near a zero of order 3 a holomorphic function looks like w = z^3. Panel (a): the unit disc of z cut into the three
sectors 2 pi k/3 < arg z < 2 pi (k + 1)/3, and the three cube roots of w_0 = (1/2) e^{0.6 i}, one in each sector.
Panel (b): the unit disc of w and the point w_0. The map z -> z^3 sends each sector onto the disc of w minus the
positive real radius, so each point w_0 != 0 has exactly three preimages near 0.

The method: the program computes the three cube roots and checks that each one cubes to w_0 and lies in its own
sector.
"""

import cmath
import math

from mhb.figlib import FULL, figure

W0 = 0.5 * cmath.exp(0.6j)
ROOTS = [abs(W0) ** (1 / 3) * cmath.exp(1j * (0.2 + 2 * math.pi * k / 3)) for k in range(3)]
for k, z in enumerate(ROOTS):
    assert abs(z ** 3 - W0) < 1e-12
    assert 2 * math.pi * k / 3 < cmath.phase(z) % (2 * math.pi) < 2 * math.pi * (k + 1) / 3


def sector(k):
    a0, a1 = 2 * math.pi * k / 3, 2 * math.pi * (k + 1) / 3
    return [(0, 0)] + [(math.cos(a0 + (a1 - a0) * j / 40), math.sin(a0 + (a1 - a0) * j / 40)) for j in range(41)]


ALT = ("Two panels. On the left, the unit disc split into three equal sectors in three colours, with one dot in "
       "each sector at the same distance from the centre. On the right, the unit disc with one dot w zero. Each "
       "sector on the left is sent onto the whole disc on the right.")


@figure("n5-argp-local-form", size=(FULL, 2.2), panels=2, share=False, alt=ALT)
def local_form(a, b):
    for c in (a, b):
        c.view(-1.3, 1.35, -1.25, 1.3)
    for k in range(3):
        a.region(sector(k), color=f"series{k + 1}", edge="ink")
        a.point((ROOTS[k].real, ROOTS[k].imag), color="ink", r=1.6)
    a.label((ROOTS[0].real, ROOTS[0].imag), "z_1", pos="right", size="scriptsize")
    a.label((ROOTS[1].real, ROOTS[1].imag), "z_2", pos="above", size="scriptsize")
    a.label((ROOTS[2].real, ROOTS[2].imag), "z_3", pos="below", size="scriptsize")
    a.caption = "Three sectors of the disc of $z$"
    b.region(sector(0) + sector(1)[1:] + sector(2)[1:], color="series4", edge="ink")
    b.segment((0, 0), (1, 0), color="ink", width=0.6, dash="dashed")
    b.point((W0.real, W0.imag), color="ink", r=1.6)
    b.label((W0.real, W0.imag), "w_0", pos="above right", size="scriptsize")
    b.caption = "Each sector covers the disc of $w = z^3$"
