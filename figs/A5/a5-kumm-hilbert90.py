"""A5, Chapter 8, fig:kumm-hilbert90. Rational points of the unit circle from Hilbert's Theorem 90.

For gamma = m + n i with 1 <= n < m <= 6 and gcd(m, n) = 1, the quotient gamma / conj(gamma) is
((m^2 - n^2) + 2mn i)/(m^2 + n^2), a point of norm 1 with rational coordinates. It is the square of gamma/|gamma|, so
its angle is twice that of gamma. The program lists the eleven points, checks that they lie on the circle and are
distinct, and checks the labelled points 2 + i -> (3/5, 4/5) and 3 + 2i -> (5/13, 12/13).
"""

import math
from fractions import Fraction as Fr

from mhb.figlib import figure

PAIRS = [(m, n) for m in range(2, 7) for n in range(1, m) if math.gcd(m, n) == 1]
assert len(PAIRS) == 11


def point(m, n):
    d = m * m + n * n
    return Fr(m * m - n * n, d), Fr(2 * m * n, d)


PTS = {mn: point(*mn) for mn in PAIRS}
assert all(x * x + y * y == 1 for x, y in PTS.values())
assert len(set(PTS.values())) == 11
assert PTS[(2, 1)] == (Fr(3, 5), Fr(4, 5)) and PTS[(3, 2)] == (Fr(5, 13), Fr(12, 13))
for (m, n), (x, y) in PTS.items():
    assert abs(math.atan2(float(y), float(x)) - 2 * math.atan2(n, m)) < 1e-12

ALT = ("A quarter of the unit circle in the first quadrant, with eleven dots on it, the points gamma over gamma bar "
       "for the Gaussian integers m + n i with n less than m at most 6 and m, n coprime. The points 3/5, 4/5 and "
       "5/13, 12/13 are labelled. A dashed ray from 0 through the hollow point 2 + i over its absolute value, at "
       "half the angle of 3/5, 4/5, shows the doubling of the angle.")


@figure("a5-kumm-hilbert90", size=(3.2, 2.9), alt=ALT)
def hilbert(c):
    c.axes(-0.1, 1.5, -0.1, 1.1, xlabel="x", ylabel="y", xticks=(1,), yticks=(1,), zero="0")
    c.arc((0, 0), 1, 0, 90, color="muted", width=0.6)
    g = complex(2, 1) / abs(complex(2, 1))
    c.helper((0, 0), (1.12 * g.real, 1.12 * g.imag))
    c.point((g.real, g.imag), hollow=True, r=2.0)
    c.label((1.12 * g.real, 1.12 * g.imag), r"\gamma/\lvert\gamma\rvert,\ \gamma = 2 + i", pos="right",
            size="footnotesize")
    for (m, n), (x, y) in PTS.items():
        c.point((float(x), float(y)), color="accent", r=2.0)
    c.point((0.6, 0.8), r"(\tfrac35, \tfrac45)", pos="above right", color="ink", r=2.6,
            size="footnotesize")
    c.point((5 / 13, 12 / 13), r"(\tfrac{5}{13}, \tfrac{12}{13})", pos="above right", color="ink", r=2.6,
            size="footnotesize")
