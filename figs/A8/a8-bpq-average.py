"""A8, Chapter 7, fig:bpq-average. An average of roots of unity whose companions have a small product.

The program takes zeta = exp(2 pi i / 5) and the four numbers alpha_j = (1 + zeta^j)/2 for j = 1, ..., 4. It checks
that |alpha_j| = cos(pi j / 5) up to sign, so 0.809 for j = 1, 4 and 0.309 for j = 2, 3, that the product of the
four is 1/16, and that the polynomial with these four roots is x^4 - 3/2 x^3 + x^2 - 1/4 x + 1/16, which does not
have integer coefficients.
"""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure

Z = [cmath.exp(2j * math.pi * k / 5) for k in range(5)]
ALPHA = [(1 + Z[j]) / 2 for j in range(1, 5)]
ABS = [abs(a) for a in ALPHA]
for j, v in zip(range(1, 5), ABS):
    assert math.isclose(v, abs(math.cos(math.pi * j / 5)), abs_tol=1e-12)
assert [round(v, 3) for v in ABS] == [0.809, 0.309, 0.309, 0.809]
assert math.isclose(math.prod(ABS), 1 / 16, abs_tol=1e-12)
P = np.poly(ALPHA)
assert np.allclose(P.imag, 0) and np.allclose(P.real, [1, -1.5, 1, -0.25, 1 / 16])

ALT = ("Left: the unit circle with the five fifth roots of unity 1, zeta, zeta squared, zeta cubed, zeta to the "
       "fourth. For each j from 1 to 4 a thin segment joins 1 to zeta to the j, and a filled dot marks its midpoint "
       "alpha j. Right: four bars of heights 0.809, 0.309, 0.309, 0.809 for j = 1, 2, 3, 4, with the note that their "
       "product is 1/16.")


@figure("a8-bpq-average", size=(FULL * 0.85, 2.2), alt=ALT)
def average(c):
    R = 1.9
    c.circle((0, 0), R, color="muted", width=0.5)
    c.segment((-R - 0.3, 0), (R + 0.3, 0), color="light", width=0.4)
    c.segment((0, -R - 0.3), (0, R + 0.3), color="light", width=0.4)
    c.point((R, 0), "1", pos="right", color="ink", hollow=True, r=1.9)
    for j in range(1, 5):
        z = Z[j]
        c.segment((R, 0), (R * z.real, R * z.imag), color="light", width=0.5)
        c.point((R * z.real, R * z.imag), r"\zeta" + ("" if j == 1 else f"^{j}"),
                pos=math.degrees(cmath.phase(z)), color="ink", hollow=True, r=1.9)
        a = ALPHA[j - 1]
        c.point((R * a.real, R * a.imag), r"\alpha_" + str(j), pos="left" if j in (1, 4) else "below",
                color="accent", r=2.1, size="footnotesize", gap=2.5)
    x0, w, hmax = 3.4, 0.7, 3.0
    c.segment((x0 - 0.2, -R), (x0 + 4 * w + 1.0, -R), color="muted", width=0.5)
    for j, v in zip(range(1, 5), ABS):
        x = x0 + (j - 1) * (w + 0.25)
        y1 = -R + hmax * v
        c.region([(x, -R), (x + w, -R), (x + w, y1), (x, y1)], color="accent", k=0.55)
        c.label((x + w / 2, y1), f"{v:.3f}", pos="above", size="scriptsize")
        c.label((x + w / 2, -R), r"|\alpha_" + str(j) + "|", pos="below", size="scriptsize")
    c.label((x0 + 2 * w + 0.4, -R + hmax + 0.55), r"\prod_j |\alpha_j| = \tfrac{1}{16}", pos="center",
            size="footnotesize")
