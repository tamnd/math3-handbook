"""G17, Chapter 8, fig:kazh-pair.

The orbit of v = 1 under the fifth roots of unity, the disc round v with the radius |zeta - 1| and the circle round v
with the radius sqrt 2. The program checks the two distances 1.1756 and 1.9021.
"""

import cmath
import math

from mhb.figlib import WIDE, figure, tint

Z = [cmath.exp(2j * math.pi * k / 5) for k in range(5)]
D = [abs(z - 1) for z in Z]
assert abs(D[1] - 1.1756) < 5e-5 and abs(D[2] - 1.9021) < 5e-5
assert D[1] < math.sqrt(2) < D[2]
assert sum(d > math.sqrt(2) for d in D) == 2
ALT = ("Five points at equal distances on a circle. A shaded disc has its centre at the point v on the right, and "
       "the two neighbours of v are on the edge of the disc. A thick line joins v to one of them. A larger dashed "
       "circle has the same centre. The other two points are outside it.")


@figure("g17-kazh-pair", size=(WIDE * 0.78, 2.7), alt=ALT)
def pair(c):
    c.view(-1.35, 2.5, -1.5, 1.5)
    c.circle((1, 0), D[1], color="accent", width=0.8, fill=tint("accent", 0.85))
    c.circle((1, 0), math.sqrt(2), color="muted", width=0.8, dash="dashed")
    c.circle((0, 0), 1, color="ink", width=0.6)
    c.path([(1, 0), (Z[1].real, Z[1].imag)], color="accent", width=1.2)
    for k, z in enumerate(Z):
        c.point((z.real, z.imag), r=2.4)
        name = "v" if k == 0 else r"\zeta v" if k == 1 else rf"\zeta^{k} v"
        c.label((z.real, z.imag), name, pos=(0, 72, 144, 216, 90)[k], gap=4)
    c.point((0, 0), color="muted", r=1.4)
    c.label((0, 0), "0", pos="below", size="footnotesize")
