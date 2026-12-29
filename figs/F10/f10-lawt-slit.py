"""F10, Chapter 8, fig:lawt-slit. The regular hull of a slit disk.

D is the open unit disk, L = [0, 1) x {0} is a slit, and D' is the closed disk with center (-1/2, 0) and radius 1/4.
The open set is U = D minus L and D'. The program works on the grid of step 1/100 on the square [-1.2, 1.2]^2, which
contains the row y = 0. A set is a boolean array; its interior is the set of the grid points whose four neighbours
(left, right, up and down) lie in it too, and the negation of an open set is the interior of its complement. The
program computes not U and not not U. It checks that not not U contains each grid point of the slit that is more than
two steps from the unit circle (all but the last two), that it contains no grid point of D', and that it differs from
the grid part of D minus D' only within two steps of the two circles. The panels are drawn from the shapes themselves.
"""

import numpy as np

from mhb.figlib import FULL, figure, style, tint

STEP = 0.01
G = np.round(np.arange(-1.2, 1.2 + STEP / 2, STEP), 10)
XX, YY = np.meshgrid(G, G)
CX, CY, R2 = -0.5, 0.0, 0.25
DISK = XX ** 2 + YY ** 2 < 1
SLIT = (np.abs(YY) < 1e-9) & (XX >= 0) & (XX < 1)
HOLE = (XX - CX) ** 2 + (YY - CY) ** 2 <= R2 ** 2 + 1e-12
U = DISK & ~SLIT & ~HOLE
assert SLIT.sum() == 100 and HOLE.sum() > 0


def interior(S):
    P = np.pad(S, 1, mode="edge")
    out = np.ones_like(S)
    n, m = S.shape
    for dy, dx in ((1, 1), (0, 1), (2, 1), (1, 0), (1, 2)):
        out &= P[dy:dy + n, dx:dx + m]
    return out


def neg(S):
    return interior(~S)


NEAR = (np.abs(np.sqrt(XX ** 2 + YY ** 2) - 1) < 2.5 * STEP) | \
       (np.abs(np.sqrt((XX - CX) ** 2 + (YY - CY) ** 2) - R2) < 2.5 * STEP)
NU = neg(U)
NNU = neg(NU)
assert NNU[SLIT & ~NEAR].all() and SLIT[NEAR].sum() == 2
assert not NNU[HOLE].any()
assert not (NNU ^ (DISK & ~HOLE))[~NEAR].any()

ALT = ("Two panels, each with a shaded unit disk drawn with a dashed edge and a small white disk D prime cut out on "
       "the left. In the left panel a solid segment, the slit L, runs from the center to the right edge of the "
       "disk. In the right panel the slit is gone and the shading is whole, while the small disk stays white.")


def panel(c, slit):
    c.view(-1.25, 1.25, -1.25, 1.25)
    c.circle((0.0, 0.0), 1.0, color="muted", dash="dashed", width=style.AXIS, fill=tint("accent", 0.8))
    c.circle((CX, CY), R2, color="ink", width=style.AXIS, fill="white")
    c.label((CX, CY), "D'", pos="center", size="footnotesize")
    if slit:
        c.segment((0.0, 0.0), (1.0, 0.0), color="ink", width=style.CURVE)
        c.point((0.0, 0.0), r=1.8)
        c.label((0.55, 0.0), "L", pos="above", size="footnotesize")
        c.caption = "$U$"
    else:
        c.caption = "$\\neg\\neg U$"


@figure("f10-lawt-slit", size=(FULL * 0.8, 2.0), panels=2, alt=ALT)
def slit_fig(a, b):
    panel(a, True)
    panel(b, False)
