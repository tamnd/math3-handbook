"""T1, Chapter 4, fig:rcp-gauss-sum-five. The Gauss sum for p = 5 as a walk in the plane.

With zeta = e^(2 pi i/5), the Gauss sum is g = zeta - zeta^2 - zeta^3 + zeta^4, since 1 and 4 are the squares modulo 5.
The four terms are drawn head to tail from 0, the plus terms in blue and the minus terms in orange, and the walk ends
at the real number sqrt 5. The fifth roots of unity are marked on the unit circle. The program checks the end point.
"""

import cmath
import math

from mhb.figlib import figure

P = 5
Z = [cmath.exp(2j * math.pi * k / P) for k in range(P)]
SIGN = {a: (1 if pow(a, 2, P) == 1 else -1) for a in range(1, P)}
TERMS = [SIGN[a] * Z[a] for a in range(1, P)]
END = sum(TERMS)
assert abs(END - math.sqrt(5)) < 1e-12

ALT = ("The unit circle with the five fifth roots of unity marked. From the origin, four arrows run head to tail: "
       "zeta in blue, minus zeta squared and minus zeta cubed in orange, and zeta to the fourth in blue. The walk "
       "ends on the positive real axis at the square root of 5, about 2.236.")


@figure("t1-rcp-gauss-sum-five", size=(3.2, 2.6), alt=ALT)
def walk(c):
    c.segment((-1.3, 0), (2.6, 0), color="muted", width=0.4)
    c.segment((0, -1.3), (0, 1.3), color="muted", width=0.4)
    c.circle((0, 0), 1.0, color="light", width=0.5)
    for k, z in enumerate(Z):
        c.point((z.real, z.imag), color="muted", r=1.3)
    c.label((Z[1].real, Z[1].imag), r"\zeta", pos="above", size="scriptsize", color="muted")
    names = [r"\zeta", r"-\zeta^2", r"-\zeta^3", r"\zeta^4"]
    pos = 0
    for a, t in enumerate(TERMS, start=1):
        q = pos + t
        col = "series1" if SIGN[a] == 1 else "series2"
        c.arrow((pos.real, pos.imag), (q.real, q.imag), color=col, width=1.0)
        mid = (pos + q) / 2
        c.label((mid.real, mid.imag), names[a - 1], pos="right" if a in (1, 2) else "left", size="scriptsize",
                color=col)
        pos = q
    c.point((END.real, END.imag), color="ink", r=2.0)
    c.label((END.real, END.imag), r"\sqrt{5}", pos="below right", size="scriptsize")
