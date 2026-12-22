"""N8, Chapter 6, fig:plch-eigenvalues. The four eigenvalues of the transform on the unit circle.

By prop:plch-hermite-transform, F e_n = (-i)^n e_n, so the eigenvalue of e_n is 1, -i, -1, i as n = 0, 1, 2, 3
modulo 4. The program checks that (-i)^n is the point at the angle -n pi/2 on the unit circle, and that the
labels list the e_n with n < 8 in the right places.
"""

import cmath
import math

from mhb.figlib import figure

PI = math.pi
for n in range(8):
    z = (-1j) ** n
    assert abs(z - cmath.exp(-1j * n * PI / 2)) < 1e-12
LABELS = {k: ", ".join(f"e_{n}" for n in range(8) if n % 4 == k) + r", \dots" for k in range(4)}
assert LABELS[1] == r"e_1, e_5, \dots"

ALT = ("The unit circle in the complex plane with four marked points: 1, labelled e_0, e_4; -i, labelled e_1, e_5; "
       "-1, labelled e_2, e_6; and i, labelled e_3, e_7. A clockwise arc inside the circle, from near 1 to near -i, shows "
       "that the transform turns each e_n by a quarter turn more than e_(n-1).")


@figure("n8-plch-eigenvalues", size=(3.2, 2.6), aspect="equal", alt=ALT)
def eigen(c):
    c.segment((-1.45, 0), (1.45, 0))
    c.segment((0, -1.35), (0, 1.35))
    c.circle((0, 0), 1, color="muted", width=0.6)
    pos = {0: "above right", 1: "below right", 2: "above left", 3: "above right"}
    names = {0: "1", 1: "-i", 2: "-1", 3: "i"}
    for k in range(4):
        z = (-1j) ** k
        p = (z.real, z.imag)
        c.point(p, color="accent", r=2.0)
        c.label(p, names[k], pos={0: "below right", 1: "below left", 2: "below left", 3: "above left"}[k],
                size="scriptsize", gap=3)
        c.label(p, LABELS[k], pos=pos[k], size="scriptsize", color="accent", gap=5)
    c.arc((0, 0), 0.75, -80, -10, color="accent", width=0.8, arrow="<-")
    c.label((0.53, -0.53), r"\times(-i)", pos="above left", size="scriptsize", color="accent", gap=2)
