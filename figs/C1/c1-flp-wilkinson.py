"""C1, Chapter 1, fig:flp-wilkinson. The roots of Wilkinson's polynomial after a change of 2^-23 in one coefficient.

The polynomial is w(x) = (x - 1)(x - 2) ... (x - 20) = x^20 - 210 x^19 + .... The program builds its coefficients
as exact integers, subtracts 2^-23 from the coefficient -210, takes the roots of numpy as starting points and
polishes each by Newton's method in Decimal with 80 digits, so that the plotted roots are right to many digits. It
checks the values that Wilkinson found: ten roots stay real, the largest of them near 20.847, and the roots 16.731 +-
2.813 i form the pair that moved furthest from the real axis. The hollow dots are the roots 1, ..., 20 of w.
"""

from decimal import Decimal as D, getcontext
from fractions import Fraction as Fr

import numpy as np

from mhb.figlib import FULL, figure

getcontext().prec = 80
C = [1]
for k in range(1, 21):
    C = [a - k * b for a, b in zip(C + [0], [0] + C)]
assert C[1] == -210 and C[-1] == 2432902008176640000
CP = [Fr(x) for x in C]
CP[1] -= Fr(1, 2 ** 23)
CD = [D(x.numerator) / D(x.denominator) for x in CP]


def newton(z0):
    zr, zi = D(z0.real), D(z0.imag)
    for _ in range(100):
        pr = pi = dr = di = D(0)
        for a in CD:
            dr, di = dr * zr - di * zi + pr, dr * zi + di * zr + pi
            pr, pi = pr * zr - pi * zi + a, pr * zi + pi * zr
        den = dr * dr + di * di
        sr, si = (pr * dr + pi * di) / den, (pi * dr - pr * di) / den
        zr, zi = zr - sr, zi - si
        if abs(sr) + abs(si) < D(10) ** -50:
            break
    return complex(float(zr), float(zi))


ROOTS = sorted({(round(z.real, 9), round(z.imag, 9)) for z in map(newton, np.roots([float(x) for x in CP]))})
assert len(ROOTS) == 20
REAL = [r for r, i in ROOTS if i == 0]
assert len(REAL) == 10 and abs(max(REAL) - 20.846908) < 1e-5
top = max(ROOTS, key=lambda z: z[1])
assert abs(top[0] - 16.730737) < 1e-5 and abs(top[1] - 2.812625) < 1e-5

ALT = ("The complex plane with the real axis from 0 to 21 and the imaginary axis from -3 to 3. Hollow dots mark the "
       "integers 1 to 20. Accent dots mark the new roots: from 1 to about 9 they sit on the hollow dots or close to "
       "them, then five pairs of roots leave the axis and form an arc that reaches 16.73 plus or minus 2.81 i, and one "
       "real root sits at 20.85.")


@figure("c1-flp-wilkinson", size=(FULL, 1.9), aspect="auto", alt=ALT)
def wilkinson(c):
    c.axes(0, 21.3, -3.3, 3.3, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=[5, 10, 15, 20],
           yticks=[-3, -2, -1, 1, 2, 3], origin=(0, 0), grid=True, over=0.4,
           bare=["x10"])  # the computed root 10.1 - 0.64i sits on the number 10
    for k in range(1, 21):
        c.point((k, 0), color="ink", hollow=True, r=2.2)
    for r, i in ROOTS:
        c.point((r, i), color="accent", r=1.5)
    c.label(top, r"16.73 + 2.81i", pos="right", size="footnotesize", color="accent")
    c.label((20.846908, 0), r"20.85", pos="above", size="footnotesize", color="accent")
