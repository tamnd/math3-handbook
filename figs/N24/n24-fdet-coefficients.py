"""N24, Chapter 2, fig:fdet-coefficients. The sizes of the coefficients c_n/n! of three power series.

Dots: the kernel with the terms j^(-3/2) cos 2 pi j(x - y), j >= 1, with the double eigenvalues j^(-3/2)/2. The
coefficients are those of the product of (1 + t j^(-3/2)/2)^2: 3000 factors, and the rest from the sums of the powers.
Squares: the kernel e^(xy). It is the sum of x^m y^m/m!, and the matrix 1/((i + j + 1) j!), cut at 14 rows, gives the
coefficients in exact fractions (the method of Faddeev and LeVerrier). Checks: c_1 = 1.4626517, c_2/2 = .1487072.
Dashed: Hadamard's bound n^(n/2) M^n/n! with M = e.
"""

import math
from fractions import Fraction

from mhb.figlib import FULL, figure

N = 12
J = 3000


def rough():
    c = [1.0] + [0.0] * N
    for j in range(1, J + 1):
        mu = j ** -1.5 / 2
        for _ in range(2):
            for n in range(N, 0, -1):
                c[n] += mu * c[n - 1]
    # the sum of j^(-3p/2) over j > J, by the midpoint rule; log of the rest of the product as a series in t
    log = [0.0] + [(-1) ** (p - 1) * 2 / p * 0.5 ** p * (J + 0.5) ** (1 - 1.5 * p) / (1.5 * p - 1)
                   for p in range(1, N + 1)]
    e = [1.0]
    for n in range(1, N + 1):
        e.append(sum(p * log[p] * e[n - p] for p in range(1, n + 1)) / n)
    return [math.fsum(c[i] * e[n - i] for i in range(n + 1)) for n in range(N + 1)]


def smooth(size, upto):
    a = [[Fraction(1, (i + j + 1) * math.factorial(j)) for j in range(size)] for i in range(size)]
    m = [[Fraction(int(i == j)) for j in range(size)] for i in range(size)]
    out = [Fraction(1)]
    for n in range(1, upto + 1):
        m = [[sum(a[i][s] * m[s][j] for s in range(size)) for j in range(size)] for i in range(size)]
        e = sum(m[i][i] for i in range(size)) / n
        out.append(abs(e))
        m = [[(e if i == j else 0) - m[i][j] for j in range(size)] for i in range(size)]
    return out


ROUGH = rough()
SMOOTH = [float(v) for v in smooth(14, 5)]
BOUND = [1.0] + [math.exp(n / 2 * math.log(n) + n - math.lgamma(n + 1)) for n in range(1, N + 1)]
assert abs(ROUGH[1] - 2.6123753) < 1e-6 and all(v > 0 for v in ROUGH)
assert abs(SMOOTH[1] - 1.4626517) < 1e-6 and abs(SMOOTH[2] - 0.1487072) < 1e-7
assert all(abs(float(u) / v - 1) < 1e-6 for u, v in zip(smooth(12, 5), SMOOTH))
assert all(s <= b * (1 + 1e-12) for s, b in zip(SMOOTH, BOUND))
print([round(math.log10(v), 2) for v in ROUGH], [round(math.log10(v), 2) for v in SMOOTH],
      [round(math.log10(v), 2) for v in BOUND])

ALT = ("Three sequences for n from 0 to 12 on a logarithmic scale, all with the value 1 at n = 0. The dashed line rises "
       "slowly to about 10 to the power 3 at n = 12. The dots rise a little at n = 1 and then fall slowly to about 10 "
       "to the power @R@. The squares fall faster and faster, to about 10 to the power @S@ at n = 5.")
ALT = ALT.replace("@R@", str(round(math.log10(ROUGH[N])))).replace("@S@", str(round(math.log10(SMOOTH[5]))))


@figure("n24-fdet-coefficients", size=(FULL * 0.82, 2.7), aspect="auto", alt=ALT)
def coefficients(c):
    c.axes(0, N + 0.4, -12, 4, xlabel="n", ylabel=r"\log_{10}", xticks=[2, 4, 6, 8, 10, 12], yticks=[-12, -8, -4, 0, 4],
           over=0.5, zero="", origin=(0, -12))
    pts = [[(n, math.log10(v)) for n, v in enumerate(s) if math.log10(v) > -12] for s in (BOUND, ROUGH, SMOOTH)]
    c.polyline(pts[0], color="series3", width=1.1, dash="dashed")
    c.polyline(pts[1], color="series1", width=0.5)
    c.points(pts[1][1:], color="series1", r=1.7)
    c.polyline(pts[2], color="series2", width=0.5)
    for p in pts[2][1:]:
        c.label(p, r"\rule{3.6pt}{3.6pt}", pos="center", color="series2")
    c.point((0, 0), color="ink", r=1.7)
    c.text((8, pts[0][8][1]), "bound", pos="above", size="scriptsize", color="series3", gap=4)
    c.text((8, pts[1][8][1]), "not smooth", pos="above right", size="scriptsize", color="series1", gap=4)
    c.label((4, pts[2][4][1]), "e^{xy}", pos="left", size="footnotesize", color="series2", gap=7)
