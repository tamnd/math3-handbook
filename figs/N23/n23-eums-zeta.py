"""N23, Chapter 2, fig:eums-zeta. The function |zeta(1/2 + it)| and three Euler-Maclaurin approximations.

The approximation Z_m(s) has N - 1 terms of the series, N^(-s)/2, N^(1-s)/(s - 1) and m corrections. The curve is
Z_10 with N = 25, whose error is below 1e-12 for t <= 30. The others are Z_4 with N = 2, 4, 6. The program checks
zeta(1/2), the three zeros, the places where the first two approximations are wrong by 0.1, and the largest error of
the third one.
"""

import cmath
import math
from fractions import Fraction

from mhb.figlib import FULL, figure


def bernoulli(n):
    b = [Fraction(1)]
    for m in range(1, n + 1):
        b.append(-sum(math.comb(m + 1, k) * b[k] for k in range(m)) / (m + 1))
    return [float(x) for x in b]


B = bernoulli(22)


def zeta(s, n, m):
    p = cmath.exp(-s * math.log(n))
    z = sum(cmath.exp(-s * math.log(k)) for k in range(1, n)) + p / 2 + p * n / (s - 1)
    u = s * p / n
    for j in range(1, m + 1):
        z += B[2 * j] / math.factorial(2 * j) * u
        u *= (s + 2 * j - 1) * (s + 2 * j) / n ** 2
    return z


def exact(t):
    return zeta(complex(0.5, t), 25, 10)


def approx(t, n):
    return zeta(complex(0.5, t), n, 4)


TS = [i / 100 for i in range(3001)]
assert abs(exact(0) + 1.460354508809587) < 1e-13
assert all(abs(exact(t)) < 1e-6 for t in (14.134725142, 21.022039639, 25.010857580))
FIRST = {n: next((t for t in TS if abs(abs(approx(t, n)) - abs(exact(t))) > 0.1), None) for n in (2, 4, 6)}
assert abs(FIRST[2] - 11.11) < 0.02 and abs(FIRST[4] - 23.74) < 0.02 and FIRST[6] is None
assert max(abs(approx(t, 6) - exact(t)) for t in TS) < 0.03
TOP = 3.4

ALT = ("The solid curve |zeta(1/2 + it)| for t from 0 to 30 starts near 1.46, falls to about 0.5 and makes waves of "
       "different heights with zeros at 14.13, 21.02 and 25.01. The dashed curve for N = 2 follows it to about t = "
       "11 and then climbs out of the picture. The curve for N = 4 with dashes and dots follows it to about t = 23. "
       "Its last wave comes too late and is too high. The dotted curve for N = 6 lies almost on the solid one.")


@figure("n23-eums-zeta", size=(FULL, 2.5), aspect="auto", alt=ALT)
def picture(c):
    c.axes(0, 32.2, 0, 3.5, xlabel="t", ylabel="", xticks=[5, 10, 15, 20, 25, 30], yticks=[1, 2, 3], over=0.4)
    c.curve([(t, abs(exact(t))) for t in TS[::5]], color="series1", width=1.0)
    for n, col, dash in ((2, "series2", "dashed"), (4, "series3", "dash dot"), (6, "series4", "dotted")):
        pts = []
        for t in TS[::5]:
            v = abs(approx(t, n))
            if v > TOP:
                break
            pts.append((t, v))
        c.curve(pts, color=col, width=1.2, dash=dash)
        if n < 6:
            c.label(pts[-1], f"N = {n}", pos="left" if n == 2 else "right", size="scriptsize", color=col, gap=4)
    c.label((27.8, 1.2), "N = 6", pos="center", size="scriptsize", color="series4")
