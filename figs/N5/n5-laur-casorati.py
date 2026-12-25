"""N5, Chapter 5, fig:laur-casorati.

The points z with e^{1/z} = 2i (filled) and with e^{1/z} = -1 (hollow), for 1 <= |k| <= 8, and the circles
|z| = 0.1 and |z| = 0.05. The points for 2i are 1/(ln 2 + i(pi/2 + 2 pi k)), and lie on the circle Re(1/z) = ln 2.
The points for -1 are 1/((2k + 1) pi i), on the imaginary axis.

The method: the program checks e^{1/z} at each point, and Re(1/z) = ln 2 for the first family.
"""

import cmath
import math

from mhb.figlib import HALF, figure

KS = [k for k in range(-8, 9) if k != 0]
P1 = [1 / (math.log(2) + 1j * (math.pi / 2 + 2 * math.pi * k)) for k in KS]
P2 = [1 / ((2 * k + 1) * math.pi * 1j) for k in KS]
assert all(abs(cmath.exp(1 / z) - 2j) < 1e-12 for z in P1)
assert all(abs(cmath.exp(1 / z) + 1) < 1e-12 for z in P2)
assert all(abs((1 / z).real - math.log(2)) < 1e-12 for z in P1)
ALT = ("Two families of points that approach the origin from above and below: filled dots on an arc of a large "
       "circle through 0 to the right of the vertical axis, and hollow dots on the vertical axis. Two small circles "
       "about 0 of radii 0.1 and 0.05.")


@figure("n5-laur-casorati", size=(HALF, 2.1), aspect="equal", alt=ALT)
def casorati(a):
    a.view(-0.3, 0.35, -0.34, 0.34)
    a.segment((-0.28, 0), (0.33, 0), color="muted", width=0.4)
    a.segment((0, -0.33), (0, 0.33), color="muted", width=0.4)
    a.circle((0, 0), 0.1, color="ink", width=0.6, dash="dashed")
    a.circle((0, 0), 0.05, color="ink", width=0.6, dash="dashed")
    c = 1 / (2 * math.log(2))
    a.arc((c, 0), c, 152, 208, color="series1", width=0.4)
    for z in P1:
        a.point((z.real, z.imag), color="series1", r=1.3)
    for z in P2:
        a.point((z.real, z.imag), color="series2", hollow=True, r=1.3)
    a.label((0.1, 0), "0.1", pos="below right", size="scriptsize")
