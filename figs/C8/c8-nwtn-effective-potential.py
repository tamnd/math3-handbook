"""C8, Chapter 1, fig:nwtn-effective-potential. The effective potential of the running orbit.

For GM = 1, m = 1 and the angular momentum M = 1.2 the effective potential is U_eff(r) = -1/r + M^2/(2 r^2) =
-1/r + 0.72/r^2. Its minimum is at r = M^2 = 1.44, with the value -1/2.88, the circular orbit. The level E = -0.28
meets it where 0.28 r^2 - r + 0.72 = 0, at r = 1 and r = 18/7 = 2.571429: the radius moves between these turning
points. The program asserts these values, and that U_eff < E strictly between them.
"""

import math

import numpy as np

from mhb.figlib import figure, style

M2 = 1.44
E = -0.28


def ueff(r):
    return -1 / r + M2 / (2 * r * r)


disc = 1 - 4 * 0.28 * 0.72
R1, R2 = (1 - math.sqrt(disc)) / 0.56, (1 + math.sqrt(disc)) / 0.56
assert abs(R1 - 1) < 1e-12 and abs(R2 - 2.571429) < 5e-7
assert abs(ueff(R1) - E) < 1e-12 and abs(ueff(R2) - E) < 1e-12
assert all(ueff(r) < E for r in np.linspace(R1 + 1e-6, R2 - 1e-6, 999))
assert abs(ueff(M2) + 1 / 2.88) < 1e-12
RS = np.linspace(0.42, 6.0, 400)

ALT = ("Graphs over r from 0 to 6. The dashed curve -1/r rises from far below toward 0. The accent curve, the "
       "effective potential, comes down from high values near r = 0, has a minimum at r = 1.44 and then rises toward "
       "0. A level line at -0.28 cuts the accent curve at r = 1 and r = 2.571, where the motion turns back.")


@figure("c8-nwtn-effective-potential", size=(4.6, 2.6), aspect="auto", alt=ALT)
def effective(c):
    c.view(-0.3, 6.6, -0.75, 0.6)
    c.axes(0, 6.0, -0.7, 0.45, xlabel="r", ylabel="", xticks=(1, 2, 3, 4, 5), yticks=(-0.5,), zero="")
    c.curve([(float(r), ueff(r)) for r in RS if ueff(r) < 0.45])
    c.path([(float(r), -1 / r) for r in RS if -1 / r > -0.7], color="ink", width=style.CTRL, dash="dashed")
    c.segment((R1, E), (R2, E), color="ink", width=style.VECTOR)
    for r in (R1, R2):
        c.segment((r, -0.09), (r, E), color="muted", width=style.CONSTR, dash="dashed")
        c.point((r, E), color="ink", r=1.8)
    c.label(((R1 + R2) / 2, E), r"E = -0.28", pos="above", size="footnotesize", gap=3)
    c.label((4.6, ueff(4.6)), r"U_{\mathrm{eff}}", pos="above", size="footnotesize", gap=3)
    c.label((4.6, -1 / 4.6), r"U = -1/r", pos="below", size="footnotesize", gap=3)
    c.point((M2, ueff(M2)), color="ink", r=1.4)
