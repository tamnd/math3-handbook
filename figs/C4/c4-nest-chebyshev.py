"""C4, Chapter 7, fig:nest-chebyshev. The scaled Chebyshev polynomial of degree 8 on [mu, L] = [1, 100], and the
polynomial of eight gradient steps with t = 1/L.

With sigma = (L + mu)/(L - mu) = 101/99, the polynomial c_8(lambda) = T_8((101 - 2 lambda)/99) / T_8(101/99) has
c_8(0) = 1 and |c_8| <= 1/T_8(101/99) = 0.386 on [1, 100]. It reaches +-0.386 at the nine points
50.5 - 49.5 cos(j pi/8), j = 0, ..., 8. The bound 2((sqrt(kappa) - 1)/(sqrt(kappa) + 1))^8 = 2 (9/11)^8 = 0.402 of
thm:itm-cg-chebyshev lies just above. Eight gradient steps with t = 1/L give (1 - lambda/100)^8, whose maximum on
[1, 100] is 0.99^8 = 0.923 at lambda = 1. The program checks these numbers."""

import math

from mhb.figlib import WIDE, figure

MU, L, K = 1.0, 100.0, 8
SIG = (L + MU) / (L - MU)


def T(k, x):
    return math.cos(k * math.acos(x)) if abs(x) <= 1 else math.copysign(1, x) ** k * math.cosh(k * math.acosh(abs(x)))


def cheb(t):
    return T(K, (L + MU - 2 * t) / (L - MU)) / T(K, SIG)


def grad(t):
    return (1 - t / L) ** K


M = 1 / T(K, SIG)
assert round(M, 3) == 0.386 and round(2 * (9 / 11) ** K, 3) == 0.402 and M < 2 * (9 / 11) ** K
ts = [MU + (L - MU) * i / 20000 for i in range(20001)]
assert abs(max(abs(cheb(t)) for t in ts) - M) < 1e-12
assert abs(max(abs(grad(t)) for t in ts) - 0.99**K) < 1e-12 and round(0.99**K, 3) == 0.923
assert abs(cheb(0) - 1) < 1e-12 and grad(0) == 1
EXT = [(L + MU) / 2 - (L - MU) / 2 * math.cos(j * math.pi / K) for j in range(K + 1)]
assert all(abs(abs(cheb(t)) - M) < 1e-12 for t in EXT)
assert all(abs(cheb(EXT[j]) - M * (-1) ** j) < 1e-12 for j in range(K + 1))

ALT = ("Two curves over lambda from 0 to 100, both equal to 1 at lambda = 0. The gradient polynomial "
       "(1 - lambda/100)^8 starts near 0.92 at lambda = 1 and falls slowly to 0 at lambda = 100. The Chebyshev "
       "polynomial drops to 0.386 at lambda = 1 and then waves between -0.386 and 0.386 on the shaded band over "
       "[1, 100], touching these levels nine times.")


@figure("c4-nest-chebyshev", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def chebyshev(c):
    c.axes(0, 114, -0.5, 1.05, xlabel=r"\lambda", ylabel="", xticks=[1, 50, 100], yticks=[-0.386, 0, 0.386, 1],
           xticklabels=["1", "50", ""], yticklabels=["-0.386", "0", "0.386", "1"], origin=(0, 0), zero="",
           grid=False, over=0.03)
    c.region([(MU, -M), (L, -M), (L, M), (MU, M)], color="accent")
    xs = [L * i / 2000 for i in range(2001)]
    c.polyline([(x, grad(x)) for x in xs], color="ink", width=0.9)
    xs = [i / 200 for i in range(200)] + [1 + 99 * i / 3000 for i in range(3001)]
    c.polyline([(x, cheb(x)) for x in xs], color="accent", width=1.1)
    c.point((MU, grad(MU)), color="ink")
    c.label((L, 0), "100", pos="below right", size="footnotesize", gap=2.6)
    c.label((42, 0.62), r"\text{gradient: } (1 - \lambda/100)^8", pos="right", size="footnotesize", gap=0)
    c.label((42, 0.86), r"\text{Chebyshev: } c_8(\lambda)", pos="right", size="footnotesize", color="accent", gap=0)
