"""T2, Chapter 1, fig:nfld-conjugates. The conjugates of cbrt 2, of zeta_5 and of sqrt 2 + sqrt 3.

The program checks each drawn point as a root of the minimal polynomial, and the number of real roots.
"""

import cmath
import math

from mhb.figlib import FULL, figure

SETS = [
    ([2 ** (1 / 3) * cmath.exp(2j * math.pi * k / 3) for k in range(3)], lambda x: x ** 3 - 2, 1),
    ([cmath.exp(2j * math.pi * k / 5) for k in range(1, 5)], lambda x: x ** 4 + x ** 3 + x * x + x + 1, 0),
    ([complex(s * math.sqrt(2) + t * math.sqrt(3)) for s in (1, -1) for t in (1, -1)],
     lambda x: x ** 4 - 10 * x * x + 1, 4),
]
for roots, f, real in SETS:
    assert all(abs(f(z)) < 1e-9 for z in roots)
    assert sum(abs(z.imag) < 1e-9 for z in roots) == real
    assert min(abs(u - v) for i, u in enumerate(roots) for v in roots[:i]) > 0.3

ALT = ("Three panels of the complex plane. Left: a real point and a complex pair on the circle of radius cbrt 2, the "
       "corners of an equilateral triangle. Middle: four corners of a regular pentagon on the unit circle, without the "
       "corner 1. Right: four points on the real axis, symmetric to 0, near 0.32 and 3.15 and their negatives.")


@figure("t2-nfld-conjugates", size=(FULL, 2.0), panels=3, share=False, alt=ALT)
def plot(a, b, d):
    for c, m in ((a, 1.7), (b, 1.7), (d, 3.7)):
        c.segment((-m, 0), (m, 0), color="muted", width=0.4)
        c.segment((0, -m), (0, m), color="muted", width=0.4)
    a.circle((0, 0), 2 ** (1 / 3), color="muted", width=0.5)
    b.circle((0, 0), 1, color="muted", width=0.5)
    for c, (roots, _, _) in zip((a, b, d), SETS):
        for z in roots:
            c.point((z.real, z.imag), color="accent", r=2.0)
    a.label((2 ** (1 / 3), 0), r"\sqrt[3]{2}", pos="above right", size="footnotesize")
    z5 = SETS[1][0][0]
    b.label((z5.real, z5.imag), r"\zeta_5", pos="above right", size="scriptsize")
    d.label((math.sqrt(2) + math.sqrt(3), 0), r"\sqrt 2 + \sqrt 3", pos="above left", size="scriptsize")
    a.caption, b.caption, d.caption = r"$x^3 - 2$", r"$x^4 + x^3 + x^2 + x + 1$", r"$x^4 - 10x^2 + 1$"
