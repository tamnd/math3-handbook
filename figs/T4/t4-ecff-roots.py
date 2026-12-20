"""T4, Chapter 6, fig:ecff-roots.

The 18 roots alpha, conj(alpha) = (a +- i sqrt(20 - a^2))/2 of T^2 - aT + 5 for the nine traces a = -4, ..., 4
allowed by Hasse's bound over F_5 (|a| <= 2 sqrt(5) < 4.48). All lie on the circle |z| = sqrt(5). The pair for
a = -3, (-3 +- i sqrt(11))/2, belongs to y^2 = x^3 + x + 1, which has 9 = 5 + 1 + 3 points over F_5.
"""

from cmath import sqrt as csqrt
from math import sqrt

from mhb.figlib import figure

R5 = sqrt(5)
ROOTS = []
for a in range(-4, 5):
    d = csqrt(a * a - 20)
    for z in ((a + d) / 2, (a - d) / 2):
        assert abs(z * z - a * z + 5) < 1e-12 and abs(abs(z) - R5) < 1e-12 and abs(z.real - a / 2) < 1e-12
        ROOTS.append((a, z))
assert len(ROOTS) == 18 and len({(round(z.real, 9), round(z.imag, 9)) for _, z in ROOTS}) == 18
assert 1 + sum(1 for x in range(5) for y in range(5) if (y * y - x ** 3 - x - 1) % 5 == 0) == 9

ALT = ("A circle of radius sqrt 5 about the origin, with real and imaginary axes. Eighteen dots on the circle, nine "
       "in the upper half and their mirror images in the lower half, at real parts -2, -1.5, ..., 2. The two dots "
       "at real part -1.5, the pair (-3 +- i sqrt 11)/2, are larger and labelled.")


@figure("t4-ecff-roots", size=(3.4, 3.2), aspect="equal", alt=ALT)
def roots(c):
    c.view(-3.3, 3.3, -3.0, 3.0)
    c.axes(-2.8, 2.8, -2.7, 2.7, xlabel=r"\mathrm{Re}", ylabel=r"\mathrm{Im}", xticks=[-2, -1, 1, 2],
           yticks=[-2, -1, 1, 2], over=0.1, zero="")
    c.circle((0, 0), R5, color="muted", width=0.6)
    for a, z in ROOTS:
        if a == -3:
            c.point((z.real, z.imag), color="accent", r=2.4)
        else:
            c.point((z.real, z.imag), color="ink", r=1.5)
    c.label((-1.5, sqrt(11) / 2), r"\tfrac{-3 + i\sqrt{11}}{2}", pos="above left", color="accent", size="small")
    c.label((-1.5, -sqrt(11) / 2), r"\tfrac{-3 - i\sqrt{11}}{2}", pos="below left", color="accent", size="small")
    c.label((R5 * 0.72, R5 * 0.72), r"\sqrt{5}", pos="above right", color="muted", size="small")
