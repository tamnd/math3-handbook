"""A5, Chapter 6, fig:ftgt-fixed-field. An orbit sum is fixed by the subgroup.

zeta = e^(2 pi i/7). The automorphism sigma_2: zeta -> zeta^2 of Q(zeta) has order 3, with the orbit
zeta -> zeta^2 -> zeta^4 -> zeta. The orbit sum eta = zeta + zeta^2 + zeta^4 is fixed by H = <sigma_2>, and equals
(-1 + i sqrt 7)/2. The other orbit gives the conjugate eta' = zeta^3 + zeta^5 + zeta^6 = (-1 - i sqrt 7)/2. The
program checks both sums and that eta is a root of x^2 + x + 2.
"""

import cmath
import math

from mhb.figlib import figure

Z = [cmath.exp(2j * math.pi * k / 7) for k in range(7)]
ETA = Z[1] + Z[2] + Z[4]
ETA2 = Z[3] + Z[5] + Z[6]
assert abs(ETA - complex(-0.5, math.sqrt(7) / 2)) < 1e-12
assert abs(ETA2 - ETA.conjugate()) < 1e-12
assert abs(ETA ** 2 + ETA + 2) < 1e-12
assert sorted(pow(2, j, 7) for j in range(3)) == [1, 2, 4]

ALT = ("The unit circle with the seven 7th roots of unity. The roots zeta, zeta squared and zeta to the fourth are "
       "drawn in the accent colour, joined by arrows zeta to zeta squared to zeta to the fourth and back, the orbit "
       "of sigma 2. Their sum eta, the point minus one half plus i root 7 over 2, is marked outside the circle. "
       "Its mirror image eta prime, the sum of the other three roots, is marked below the real axis.")


@figure("a5-ftgt-fixed-field", size=(3.2, 3.2), alt=ALT)
def orbit(c):
    c.segment((-1.55, 0), (1.55, 0), color="light", width=0.4)
    c.segment((0, -1.55), (0, 1.55), color="light", width=0.4)
    c.circle((0, 0), 1, color="muted", width=0.5)
    pos = {0: "right", 1: "above right", 2: "above", 3: "left", 4: "below left", 5: "below", 6: "below right"}
    names = {0: "1", 1: r"\zeta", 2: r"\zeta^2", 3: r"\zeta^3", 4: r"\zeta^4", 5: r"\zeta^5", 6: r"\zeta^6"}
    for k, z in enumerate(Z):
        col = "accent" if k in (1, 2, 4) else "ink"
        c.point((z.real, z.imag), names[k], pos=pos[k], color=col, size="footnotesize")
    for a, b in ((1, 2), (2, 4), (4, 1)):
        p, q = Z[a], Z[b]
        d = (q - p) * 0.1
        p, q = p + d, q - d
        c.arrow((p.real, p.imag), (q.real, q.imag), color="accent", width=0.6)
    c.point((ETA.real, ETA.imag), r"\eta = \zeta + \zeta^2 + \zeta^4", pos="right", color="accent",
            size="footnotesize")
    c.point((ETA2.real, ETA2.imag), r"\eta' = \zeta^3 + \zeta^5 + \zeta^6", pos="right", color="ink",
            hollow=True, size="footnotesize")
