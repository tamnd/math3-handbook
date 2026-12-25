"""T2, Chapter 2, fig:nrmd-pure-cubic. The discriminant of Q(cbrt m) for cube-free m from 2 to 50.

With m = h k^2 (h, k coprime and square-free) the integral basis is 1, t, t^2/k, and in case 2, m = 1 or -1 mod 9, the
last element is (k^2 + e k^2 t + t^2)/(3k). The program does not use this. It starts with the powers of t: while an
element of (1/p) of the lattice outside the lattice is an integer, it is added. The result is then compared with
-27 h^2 k^2 (case 1) and -3 h^2 k^2 (case 2).
"""

import math
from fractions import Fraction as F
from itertools import product

from mhb.figlib import figure


def charpoly(z, m):
    """Trace, second coefficient and norm of a + b t + c t^2 with t^3 = m."""
    a, b, c = z
    return 3 * a, 3 * a * a - 3 * m * b * c, a ** 3 + m * b ** 3 + m * m * c ** 3 - 3 * m * a * b * c


def discriminant(m):
    w, d = [(F(1), F(0), F(0)), (F(0), F(1), F(0)), (F(0), F(0), F(1))], -27 * m * m
    for p in [p for p in range(2, 51) if 27 * m * m % (p * p) == 0 and all(p % q for q in range(2, p))]:
        more = True
        while more and d % (p * p) == 0:
            more = False
            for k in range(3):   # k is the place of the last nonzero coefficient
                for low in product(range(p), repeat=k):
                    z = tuple(sum(ci * wi[j] for ci, wi in zip((*low, 1), w)) / p for j in range(3))
                    if all(t.denominator == 1 for t in charpoly(z, m)):
                        w[k], d, more = z, d // (p * p), True
                        break
                if more:
                    break
    return d


DATA = {}
for m in range(2, 51):
    if any(m % q ** 3 == 0 for q in (2, 3)):
        continue
    k = math.prod(q for q in (2, 3, 5, 7) if m % (q * q) == 0)
    h = m // (k * k)
    case2 = m % 9 in (1, 8)
    assert discriminant(m) == (-3 if case2 else -27) * h * h * k * k
    DATA[m] = (h * k if case2 else 3 * h * k, case2)
assert all(v <= (m if c else 3 * m) for m, (v, c) in DATA.items())
assert DATA[2] == (6, False) and DATA[10] == (10, True) and DATA[6][0] == DATA[12][0] == 18

ALT = ("Points over m from 2 to 50. Most full points, case 1, lie on the line y = 3m, the others below it. The hollow "
       "points, case 2, at m = 10, 17, 19, 26, 28, 35, 37, 44, 46, lie on the line y = m or below it.")
C2 = [m for m, (_, c) in DATA.items() if c]
assert C2 == [10, 17, 19, 26, 28, 35, 37, 44, 46]


@figure("t2-nrmd-pure-cubic", size=(4.7, 2.7), aspect="auto", alt=ALT)
def plot(c):
    c.view(-2, 56, -10, 158)
    c.axes(0, 51, 0, 150, xlabel="m", ylabel=r"\sqrt{\lvert d_K\rvert / 3}", xticks=[10, 20, 30, 40, 50],
           yticks=[50, 100, 150], over=1.0)
    c.segment((0, 0), (50, 150), color="muted", width=0.6)
    c.segment((0, 0), (50, 50), color="muted", width=0.6)
    c.label((50, 150), "y = 3m", pos="right", size="footnotesize")
    c.label((50, 50), "y = m", pos="right", size="footnotesize")
    for m, (v, case2) in DATA.items():
        c.point((m, v), color="series2" if case2 else "series1", hollow=case2, r=1.7)
    for y, col, hol, t in ((140, "series1", False, "case 1"), (126, "series2", True, "case 2")):
        c.point((5, y), color=col, hollow=hol, r=1.7)
        c.text((5, y), t, pos="right", size="footnotesize")
