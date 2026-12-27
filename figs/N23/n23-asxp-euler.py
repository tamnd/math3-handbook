"""N23, Chapter 5, fig:asxp-euler. The function S(x) = integral of e^(-t)/(1 + xt) over t > 0, and four partial sums.

The sums are s_N(x) = sum over n < N of (-1)^n n! x^n for N = 2, 3, 6, 9. The program computes S with the rule of Simpson
and compares S(0.1) with 0.9156333394 and S(0.5) with 0.7226572. It checks the sign and the bound N! x^N of each error,
and the places x = 0.35 and x = 0.25 where the sums with 6 and 9 terms leave the picture.
"""

import math

from mhb.figlib import FULL, figure

Y0, Y1 = 0.4, 1.2


def S(x, top=50.0, m=5000):
    h = top / m
    f = [math.exp(-k * h) / (1 + x * k * h) for k in range(m + 1)]
    return h / 3 * (f[0] + f[-1] + 4 * sum(f[1:-1:2]) + 2 * sum(f[2:-1:2]))


def s(N, x):
    return sum((-1) ** n * math.factorial(n) * x**n for n in range(N))


assert abs(S(0.1) - 0.9156333394) < 1e-9 and abs(S(0.5) - 0.7226572) < 1e-6
XS = [i / 100 for i in range(51)]
VAL = [S(x) for x in XS]
for _N in (2, 3, 6, 9):
    for _x, _v in zip(XS, VAL):
        assert 0 <= (-1) ** _N * (_v - s(_N, _x)) + 1e-9 and abs(_v - s(_N, _x)) <= math.factorial(_N) * _x**_N + 1e-9


def leave(N):
    """The first x where s_N is outside the picture, or 0.5."""
    x = 0.0
    while x < 0.5 and Y0 <= s(N, x) <= Y1:
        x += 1e-5
    return min(x, 0.5)


assert leave(2) == leave(3) == 0.5 and round(leave(6), 2) == 0.35 and round(leave(9), 2) == 0.25

ALT = ("Five curves start at the height 1. A thick curve falls slowly to about 0.72 at x = 0.5. The straight line of the sum "
       "with 2 terms is below it, and the parabola of the sum with 3 terms is above it. The sum with 6 terms stays with the "
       "thick curve until about 0.15 and then falls out of the picture. The sum with 9 terms stays with it until about "
       "0.15 and then rises out of the picture.")


@figure("n23-asxp-euler", size=(FULL * 0.85, 2.7), aspect="auto", alt=ALT)
def euler(c):
    c.axes(0, 0.52, Y0, Y1, xlabel="x", ylabel="", xticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5], yticks=[0.4, 0.6, 0.8, 1, 1.2],
           over=0.02, zero="", origin=(0, Y0))
    c.segment((0.1, Y0), (0.1, Y1), color="muted", width=0.7, dash="dashed")
    for N, col, dash in ((2, "series2", "solid"), (3, "series3", "solid"), (6, "series2", "dash dot"),
                         (9, "series3", "dash dot")):
        end = leave(N)
        c.polyline([(end * i / 100, s(N, end * i / 100)) for i in range(101)], color=col, width=0.9, dash=dash)
    c.polyline(list(zip(XS, VAL)), color="series1", width=1.8)
    c.label((0.45, VAL[45]), "S", pos="above", size="footnotesize", color="series1", gap=3)
    c.label((0.45, s(2, 0.45)), "2", pos="below left", size="footnotesize", color="series2", gap=2)
    c.label((0.45, s(3, 0.45)), "3", pos="above", size="footnotesize", color="series3", gap=3)
    c.label((0.335, s(6, 0.335)), "6", pos="right", size="footnotesize", color="series2", gap=4)
    c.label((0.24, s(9, 0.24)), "9", pos="right", size="footnotesize", color="series3", gap=4)
