"""N3, Chapter 7, fig:nsp-m-test.

The M-test for the series sum_{k >= 1} cos(kx)/k^2 on [0, 2 pi]. Its sum is f(x) = pi^2/6 - pi x/2 + x^2/4, a
parabola. Here |cos(kx)/k^2| <= 1/k^2 = M_k, so the partial sum s_n lies in the band of half width
t_n = sum_{k > n} 1/k^2 about f. The band is drawn for n = 2, where t_2 = pi^2/6 - 5/4 = 0.395, with s_2 inside it,
and the partial sum s_8, which is close to f.

The method: the program checks on a grid that |s_n - f| <= t_n for n = 2 and 8, with equality at x = 0.
"""

import math

from mhb.figlib import FULL, figure

XS = [2 * math.pi * i / 600 for i in range(601)]


def f(x):
    return math.pi ** 2 / 6 - math.pi * x / 2 + x * x / 4


def s(n):
    return lambda x: sum(math.cos(k * x) / k ** 2 for k in range(1, n + 1))


def tail(n):
    return math.pi ** 2 / 6 - sum(1 / k ** 2 for k in range(1, n + 1))


for n in (2, 8):
    assert max(abs(s(n)(x) - f(x)) for x in XS) <= tail(n) + 1e-12
    assert abs(abs(s(n)(0) - f(0)) - tail(n)) < 1e-12
T2 = tail(2)
assert abs(T2 - 0.395) < 5e-4
ALT = ("Axes with x from 0 to 2 pi. A shaded band follows a parabola f that is highest at both ends and lowest in "
       "the middle. A wavy partial sum s_2 stays inside the band and touches its lower edge at x = 0 and 2 pi. A "
       "second partial sum s_8 lies close to the parabola.")


@figure("n3-nsp-m-test", size=(FULL * 0.85, 2.0), alt=ALT)
def mtest(c):
    c.view(-0.5, 7.3, -1.25, 2.35)
    up = [(x, f(x) + T2) for x in XS]
    lo = [(x, f(x) - T2) for x in XS[::-1]]
    c.region(up + lo, color="series1")
    c.axes(0, 2 * math.pi + 0.3, -1.0, 2.05, xticks=(math.pi, 2 * math.pi), xticklabels=(r"\pi", r"2\pi"),
           yticks=(-1, 1), over=0.15)
    c.curve([(x, f(x)) for x in XS], color="series1", width=1.2)
    c.curve([(x, s(2)(x)) for x in XS], color="series2", width=0.8)
    c.curve([(x, s(8)(x)) for x in XS], color="series3", width=0.6, dash="dashed")
    c.label((math.pi, f(math.pi) - T2), r"f - t_2", pos="below", size="scriptsize", color="series1")
    c.label((0.55, f(0.55) + T2), r"f + t_2", pos="above right", size="scriptsize", color="series1")
    c.label((2.0, s(2)(2.0)), "s_2", pos="below left", size="scriptsize", color="series2")
