"""N8, Chapter 3, fig:ltwo-holder. The Hoelder function |theta|^0.6 and the partial sums of sum |f^(n)|.

For f(theta) = |theta|^a, a = 0.6, f^(0) = pi^a/(a + 1) and, integrating by parts, f^(n) = -(a/(pi n^(1+a))) J(n pi)
for n >= 1, where J(X) = int_0^X u^(-a) sin u du > 0. So f^(n) < 0 for n != 0, of order n^(-1.6). Since f(0) = 0 =
sum f^(n), sum |f^(n)| = 2 f^(0) = pi^0.6/0.8 = 2.4843. The program computes J on each interval [k pi, (k+1) pi]
by Gauss-Legendre quadrature (after u = w^(5/3) on the first interval, which removes the singularity), checks
J(infinity) = Gamma(a) sin(a pi/2) = 1.2048, checks f^(n) for small n against a midpoint rule, and checks that the partial sums increase to 2.4843. For the square wave the partial sums are
(4/pi) sum_{k odd <= N} 1/k, which differ from (2/pi)(log N + gamma + log 2) by less than 0.07 for N >= 10.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

PI = math.pi
A = 0.6
NMAX = 1000
X, W = np.polynomial.legendre.leggauss(40)


def gauss(f, a, b):
    return float(np.sum(W * f((b - a) / 2 * X + (a + b) / 2)) * (b - a) / 2)


first = gauss(lambda w: (5 / 3) * np.sin(w ** (5 / 3)), 0.0, PI ** 0.6)
pieces = [first] + [gauss(lambda u: u ** (A - 1) * np.sin(u), k * PI, (k + 1) * PI) for k in range(1, NMAX + 1)]
J = np.cumsum(pieces)
JINF = math.gamma(A) * math.sin(A * PI / 2)
assert abs((J[NMAX - 1] + J[NMAX]) / 2 - JINF) < 1e-4
assert all(J > 0)
C0 = PI ** A / (A + 1)
COEF = [C0] + [-(A / (PI * n ** (1 + A))) * J[n - 1] for n in range(1, NMAX + 1)]
M = 200000
mid = (np.arange(M) + 0.5) * PI / M
for n in (1, 2, 3, 7):
    direct = float(np.sum(mid ** A * np.cos(n * mid)) / M)
    assert abs(direct - COEF[n]) < 1e-5
assert all(c < 0 for c in COEF[1:])
LIMIT = PI ** A / 0.8
assert round(LIMIT, 4) == 2.4843 and abs(LIMIT - 2 * C0) < 1e-12
SUMS = np.cumsum([C0] + [2 * abs(c) for c in COEF[1:]])
assert all(np.diff(SUMS) > 0) and SUMS[-1] < LIMIT and LIMIT - SUMS[-1] < 0.02
SQ = np.cumsum([0.0] + [4 / (PI * k) if k % 2 else 0.0 for k in range(1, NMAX + 1)])
OFF = 2 / PI * (0.5772156649 + math.log(2))
assert all(abs(SQ[N] - 2 / PI * math.log(N) - OFF) < 0.07 for N in range(10, NMAX + 1))
L = math.log10
NS = sorted({int(round(10 ** (j / 40))) for j in range(0, 121)})

ALT = ("Two panels. Left: the graph of |theta|^0.6 on the interval from -pi to pi, a cusp at 0 rising to about 1.99 "
       "at the ends. Right: on a logarithmic N-axis from 1 to 1000, the partial sums of the moduli of the "
       "coefficients. For |theta|^0.6 they rise quickly and level off under a dashed line at 2.4843. For the square "
       "wave they grow along a straight line in log N, past 5 at N = 1000.")


@figure("n8-ltwo-holder", size=(FULL * 0.95, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def holder(left, right):
    left.axes(-PI - 0.1, PI + 0.5, 0, 2.3, xlabel=r"\theta", ylabel="", xticks=[-PI, PI],
              xticklabels=[r"-\pi", r"\pi"], yticks=[1, PI ** A], yticklabels=["1", r"\pi^{0.6}"], over=0.25,
              zero="")
    left.function(lambda t: abs(t) ** A, -PI, PI, n=801, color="series1", width=1.0)
    left.caption = r"$|\theta|^{0.6}$"
    right.axes(0, 3.05, 0, 6.0, xlabel="N", ylabel="", xticks=[0, 1, 2, 3], xticklabels=["1", "10", "100", "1000"],
               yticks=[2, LIMIT, 4, 6], yticklabels=["2", "", "4", "6"], over=0.12, zero="")
    right.segment((0, LIMIT), (3.05, LIMIT), color="muted", width=0.7, dash="dashed")
    right.label((3.05, LIMIT), "2.4843", pos="below left", size="scriptsize", color="muted", gap=2)
    right.polyline([(L(N), float(SUMS[N])) for N in NS], color="series1", width=0.9)
    right.polyline([(L(N), float(SQ[N])) for N in NS], color="series2", width=0.9, dash="dashed")
    right.label((L(30), float(SUMS[30])), r"|\theta|^{0.6}", pos="above left", size="scriptsize", color="series1",
                gap=3)
    right.label((L(200), float(SQ[200])), r"\operatorname{sgn}\theta", pos="above left", size="scriptsize",
                color="series2", gap=3)
    right.caption = r"$\sum_{|n| \le N} |\hat f(n)|$"
