"""N23, Chapter 1, fig:gmfn-errors. The relative error of three methods for Gamma(2 + 3i) against the work n.

A is the quotient n^z n! / (z(z + 1)...(z + n)) of Gauss. B is the shift by m = n/2 steps with K = n/2 terms of the power
series at the integer c = m + 2. C is the trapezoidal rule with n nodes on the parabola t = mu (1 + iu)^2 with
mu = pi n/24 and the step 6/n. The program computes all three in double precision, as the Go program of the chapter does,
and checks the errors for n = 8, 16, 24 against the table of the section. The reference value is
1/Gamma(2 + 3i) = -5.4166432223137500 - 6.0332171487107935 i.
"""

import cmath
import math

from mhb.figlib import FULL, figure

Z = 2 + 3j
EXACT = 1 / complex(-5.4166432223137500, -6.0332171487107935)
EULER = 0.5772156649015329


def gauss(n):
    p = cmath.exp(Z * math.log(n)) / Z
    for k in range(1, n + 1):
        p *= k / (Z + k)
    return p


def tail(k, c):
    """The sum of j^(-k) over j >= c: a direct sum and the first terms of the formula of Euler and Maclaurin."""
    j = c + 60
    s = math.fsum(i ** -k for i in range(c, j))
    s += j ** (1.0 - k) / (k - 1) + 0.5 * j ** -k + k / 12 * j ** (-k - 1.0)
    return s - k * (k + 1) * (k + 2) / 720 * j ** (-k - 3.0)


def shift(n):
    m = terms = n // 2
    c, w = m + 2, 3j
    s = math.lgamma(c) + (math.fsum(1 / j for j in range(1, c)) - EULER) * w
    power = w
    for k in range(2, terms + 1):
        power *= -w
        s -= power * tail(float(k), c) / k
    for j in range(m):
        s -= cmath.log(Z + j)
    return cmath.exp(s)


def contour(n):
    mu, h = math.pi * n / 24, 6 / n
    s = 0
    for k in range(-n // 2, n // 2):
        t = complex(1, (k + 0.5) * h)
        s += cmath.exp(mu * t * t) * cmath.exp((1 - 2 * Z) * cmath.log(t))
    return 1 / (cmath.exp((1 - Z) * math.log(mu)) * s * h / math.pi)


def err(method, n):
    return max(abs(method(n) / EXACT - 1), 1e-17)


NS = list(range(4, 42, 2))
TABLE = {8: (8.7e-1, 1.2e-2, 1.4e-1), 16: (4.6e-1, 3.9e-6, 7.2e-5), 24: (3.1e-1, 2.6e-10, 2.7e-8)}
for _n, _row in TABLE.items():
    for _f, _v in zip((gauss, shift, contour), _row):
        assert abs(err(_f, _n) / _v - 1) < 0.05
assert err(shift, 32) < 1e-13 and err(contour, 32) < 1e-10 and err(contour, 40) < 1e-13

ALT = ("Three broken lines with dots show the logarithm of the relative error for n from 4 to 40. The line A stays near 0. "
       "The line B falls fastest and stays close to -14 from n = 32 on. From n = 8 on, the line C falls on nearly a "
       "straight line, to about -14.4 at n = 40. A dashed horizontal line is at -16.")


@figure("n23-gmfn-errors", size=(FULL * 0.72, 2.6), aspect="auto", alt=ALT)
def errors(c):
    c.axes(2, 41, -17, 1, xlabel="n", ylabel=r"\log_{10}", xticks=[8, 16, 24, 32, 40], yticks=[-16, -12, -8, -4, 0],
           over=1.2, zero="", origin=(2, -17))
    c.segment((2, -16), (41, -16), color="muted", width=0.8, dash="dashed")
    for f, col, name, at, pos in ((gauss, "series1", "A", 34, "below"), (shift, "series2", "B", 16, "below left"),
                                  (contour, "series3", "C", 26, "above right")):
        pts = [(n, math.log10(err(f, n))) for n in NS]
        c.polyline(pts, color=col, width=1.0)
        c.points(pts, color=col, r=1.3)
        c.label((at, math.log10(err(f, at))), name, pos=pos, size="footnotesize", color=col, gap=4)
