"""N7, Chapter 2, fig:hilb-legendre. The Legendre polynomials P_0, ..., P_5, and the Legendre projections of |x|.

The left panel draws P_0, ..., P_5 on [-1, 1]; the program checks P_2 = (3x^2 - 1)/2 and P_4 = (35x^4 - 30x^2 + 3)/8,
that P_n(1) = 1, and that the P_n are orthogonal with the norms 2/(2n + 1).
The coefficient of |x| on the Legendre polynomial P_n is a_n = (2n + 1)/2 <P_n, |x|>, and the projection p_n on the
polynomials of degree at most n is the sum of a_k P_k for k <= n. By Parseval the squared error is
2/3 - sum a_k^2 2/(2k + 1). The program builds P_n with exact fractions by Bonnet's recursion, checks the coefficients
1/2, 5/8, -3/16, 13/128, ... and the squared errors 1/6, 1/96, 1/384, ..., 147/524288 of the text, and draws p_2, p_4
and p_10 with the errors for n = 0, 2, ..., 10 in the other two panels.
"""

import math
from fractions import Fraction as Fr

from mhb.figlib import FULL, figure


def legendre(n):
    """The coefficient lists (constant term first) of P_0, ..., P_n."""
    P = [[Fr(1)], [Fr(0), Fr(1)]]
    for k in range(1, n):
        a = [Fr(0)] + [(2 * k + 1) * c for c in P[k]]
        b = P[k - 1] + [Fr(0)] * 2
        P.append([(x - k * y) / (k + 1) for x, y in zip(a, b)])
    return P[: n + 1]


def moment(i):
    """The integral of x^i over [-1, 1]."""
    return Fr(0) if i % 2 else Fr(2, i + 1)


def abs_moment(i):
    """The integral of x^i |x| over [-1, 1]."""
    return Fr(0) if i % 2 else Fr(2, i + 2)


NMAX = 10
P = legendre(NMAX)
assert P[2] == [Fr(-1, 2), 0, Fr(3, 2)] and P[4] == [Fr(3, 8), 0, Fr(-30, 8), 0, Fr(35, 8)]
for m in range(6):
    assert sum(P[m]) == 1
    for n in range(6):
        ip = sum(a * b * moment(i + j) for i, a in enumerate(P[m]) for j, b in enumerate(P[n]))
        assert ip == (Fr(2, 2 * n + 1) if m == n else 0)
A = [Fr(2 * n + 1, 2) * sum(c * abs_moment(i) for i, c in enumerate(P[n])) for n in range(NMAX + 1)]
assert A[0] == Fr(1, 2) and A[2] == Fr(5, 8) and A[4] == Fr(-3, 16) and A[6] == Fr(13, 128)
assert A[8] == Fr(-17, 256) and A[10] == Fr(49, 1024) and all(A[n] == 0 for n in range(1, NMAX + 1, 2))
ERR2 = []
e = Fr(2, 3)
for n in range(NMAX + 1):
    e -= A[n] ** 2 * Fr(2, 2 * n + 1)
    ERR2.append(e)
assert ERR2[0] == Fr(1, 6) and ERR2[2] == Fr(1, 96) and ERR2[4] == Fr(1, 384) and ERR2[10] == Fr(147, 524288)
assert abs(math.sqrt(ERR2[10]) - 0.0167) < 5e-5


def proj(n):
    coef = [Fr(0)] * (n + 1)
    for k in range(n + 1):
        for i, c in enumerate(P[k]):
            coef[i] += A[k] * c
    fl = [float(c) for c in coef]
    return lambda x: sum(c * x ** i for i, c in enumerate(fl))


ALT = ("Three panels. Left: the Legendre polynomials of the degrees 0 to 5 on the interval from -1 to 1. The "
       "polynomial of degree n has n roots inside the interval, and each of them has the value 1 at the right end. "
       "Middle: the V-shaped graph of |x| and three smooth even polynomials close to it, of the degrees 2, 4 and 10. "
       "The higher the degree, the closer the polynomial follows the corner at 0. Right: dots for the error of the "
       "projection of degree n, for n = 0, 2, 4, 6, 8 and 10, falling from about 0.41 to about 0.017.")


def poly(n):
    fl = [float(c) for c in P[n]]
    return lambda x: sum(c * x ** i for i, c in enumerate(fl))


@figure("n7-hilb-legendre", size=(FULL, 2.0), panels=3, share=False, aspect="auto", ratios=(1.15, 1, 0.9), alt=ALT)
def legendre_fig(first, left, right):
    first.axes(-1.05, 1.2, -1.1, 1.1, xlabel="x", ylabel="", xticks=[1], yticks=[-1], over=0.06, zero="")
    first.function(poly(0), -1, 1, n=2, color="ink", width=1.0)
    first.label((-0.55, 1.0), "P_0 = 1", pos="above", size="scriptsize", color="ink", gap=1.5)
    places = {1: (0.45, "below right"), 2: (-0.3, "below"), 3: (-0.45, "above"), 4: (0.06, "above right"),
              5: (0.87, "below right")}
    for n in range(1, 6):
        col, dash = f"series{n}", ("solid", "dashed", "dotted", "dash dot", "densely dashed")[n - 1]
        first.function(poly(n), -1, 1, n=300, color=col, width=0.9, dash=dash)
        x, pos = places[n]
        first.label((x, poly(n)(x)), f"P_{n}", pos=pos, size="scriptsize", color=col, gap=1.5)
    first.caption = "$P_0, \\dots, P_5$"
    left.axes(-1.05, 1.05, 0, 1.1, xlabel="x", ylabel="", xticks=[-1, 1], yticks=[0.5, 1], over=0.06, zero="")
    left.path([(-1, 1), (0, 0), (1, 1)], color="ink", width=1.2)
    styles = ((2, "series1", "dashed"), (4, "series2", "dotted"), (10, "series3", "solid"))
    for n, col, dash in styles:
        left.function(proj(n), -1, 1, n=300, color=col, width=0.9, dash=dash)
    left.label((-1.0, float(proj(2)(-1.0))), "p_2", pos="left", size="scriptsize", color="series1", gap=3)
    left.label((1.0, float(proj(4)(1.0))), "p_4", pos="right", size="scriptsize", color="series2",
               gap=1.5)
    left.label((0.45, float(proj(10)(0.45))), "p_{10}", pos="below right", size="scriptsize", color="series3",
               gap=5)
    left.caption = "$|x|$ and $p_2$, $p_4$, $p_{10}$"
    right.axes(0, 10.6, 0, 0.45, xlabel="n", ylabel="", xticks=[0, 2, 4, 6, 8, 10], yticks=[0.1, 0.2, 0.3, 0.4],
               over=0.03, zero="")
    pts = [(n, math.sqrt(ERR2[n])) for n in range(0, NMAX + 1, 2)]
    right.path(pts, color="series1", width=0.5, dash="dotted")
    for p in pts:
        right.point(p, color="series1", r=1.6)
    right.label(pts[0], r"1/\sqrt 6", pos="right", size="scriptsize", color="series1", gap=3)
    right.caption = r"the error $\lVert |x| - p_n \rVert_2$"
