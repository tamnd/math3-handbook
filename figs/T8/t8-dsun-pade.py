"""T8, Chapter 10, fig:dsun-pade. The approximants a_r, b_r of the cube root of 2 for r = 0, ..., 12.

The program computes the integers a_r and b_r with fractions, and checks the two bounds k0 Q^r and l0 E^r of the proof.
"""

from decimal import Decimal as D, getcontext
from fractions import Fraction as F
from math import comb, log10

from mhb.figlib import figure

getcontext().prec = 120


def binom(x, k):
    r = F(1)
    for i in range(k):
        r = r * (x - i) / (i + 1)
    return r


def v3(r):
    s = 0
    while r:
        r //= 3
        s += r
    return s


Z = F(3, 128)
A, B = [], []
for r in range(13):
    x = [binom(r + F(1, 3), k) * comb(2 * r - k, r) * (-1) ** k for k in range(r + 1)]
    w = [binom(F(-1, 3), k) * (-1) ** k for k in range(r + 1)]
    u = [sum(x[i] * w[k - i] for i in range(k + 1)) for k in range(r + 1)]
    n = 128**r * 3 ** v3(r)
    a, b = (m * n * sum(q * Z**k for k, q in enumerate(p)) for m, p in ((4, x), (5, u)))
    assert a.denominator == b.denominator == 1
    A.append(int(a))
    B.append(int(b))
assert list(zip(A, B))[:3] == [(4, 5), (1008, 1270), (382520, 481945)]
ALPHA = D(2) ** (D(1) / 3)
ERR = [abs(a * ALPHA - b) for a, b in zip(A, B)]
K0, Q, L0, E = 8.0160, 877, 0.04, 0.0308083
S = (D(1) - D(3) / 128).sqrt()
assert 128 * D(3).sqrt() * (1 + S) ** 2 < 877 and abs(9 * D(3).sqrt() / (128 * (1 + S) ** 2) - D(E)) < D("1e-6")
UP = [(r, log10(a)) for r, a in enumerate(A)]
LOW = [(r, float(e.log10())) for r, e in enumerate(ERR)]
assert all(y <= log10(K0) + r * log10(Q) for r, y in UP) and all(y <= log10(L0) + r * log10(E) + 1e-9 for r, y in LOW)

ALT = ("A plot with r from 0 to 12 on the horizontal axis and powers of ten on the vertical axis. One row of points, "
       "the numbers a_r, goes up to about 10^35, close to the line k_0 Q^r and below it. A second row, the errors, "
       "goes down to about 10^-20, close to the line l_0 E^r and below it.")


@figure("t8-dsun-pade", size=(4.9, 3.0), aspect="auto", alt=ALT)
def plot(c):
    c.view(-1.6, 15.6, -23, 40)
    c.axes(0, 13, -21, 38, xlabel="r", ylabel="", xticks=[2, 4, 6, 8, 10, 12], yticks=[-20, -10, 10, 20, 30],
           yticklabels=["10^{-20}", "10^{-10}", "10^{10}", "10^{20}", "10^{30}"], zero="", over=0)
    c.path([(0, log10(K0)), (12.4, log10(K0) + 12.4 * log10(Q))], color="series1", width=0.8)
    c.path([(0, log10(L0)), (12.4, log10(L0) + 12.4 * log10(E))], color="series2", width=0.8)
    for p in UP:
        c.point(p, color="series1", r=1.8)
    for p in LOW:
        c.point(p, color="series2", r=1.8)
    c.label((8, log10(K0) + 8 * log10(Q)), "k_0Q^r", pos="above left", color="series1", size="footnotesize", gap=4)
    c.label((8, log10(L0) + 8 * log10(E)), "l_0E^r", pos="below left", color="series2", size="footnotesize", gap=4)
    c.label((12.5, UP[12][1]), "a_r", pos="right", color="series1", size="footnotesize")
    c.label((12.5, LOW[12][1]), r"\lvert a_r\sqrt[3]{2} - b_r\rvert", pos="right", color="series2", size="footnotesize")
