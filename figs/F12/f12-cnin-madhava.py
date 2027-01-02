"""F12, Chapter 5, fig:cnin-madhava. The error of the partial sums of the series for pi, 4 S_n with
S_n = 1 - 1/3 + ... + (-1)^(n-1)/(2n - 1), with no correction, with the first correction n/(4n^2 + 1) and with the
second correction (n^2 + 1)/(n(4n^2 + 5)) of Whish 1834, p. 513, read with p = 2n. Each corrected value is
4(S_n + (-1)^n c_n). The plot shows log10 of the absolute error for n = 1, ..., 50. The program computes the sums in
exact fractions, with pi enclosed to 30 decimals, and checks the errors of the text for n = 5, 10, 20 and 50."""
import math
import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

PI_LO = F("3.141592653589793238462643383279")
PI_HI = PI_LO + F(1, 10 ** 30)


def corr(n, k):
    return [F(0), F(n, 4 * n * n + 1), F(n * n + 1, n * (4 * n * n + 5))][k]


def err(n, k):
    """The error 4(S_n + (-1)^n c_n) - pi, as an interval [lo, hi]."""
    s = sum(F((-1) ** (j - 1), 2 * j - 1) for j in range(1, n + 1))
    v = 4 * (s + (-1) ** n * corr(n, k))
    return v - PI_HI, v - PI_LO


NS = range(1, 51)
LOGS = {}
for k in range(3):
    pts = []
    for n in NS:
        lo, hi = err(n, k)
        assert lo * hi > 0
        pts.append((n, math.log10(abs(float(lo)))))
    LOGS[k] = pts

TEXT = {(5, 1): 7.008e-5, (10, 1): -2.411e-6, (20, 1): -7.740e-8,
        (5, 2): -5.352e-6, (10, 2): 5.176e-8, (20, 2): 4.301e-10}
for (n, k), want in TEXT.items():
    lo, _ = err(n, k)
    assert math.isclose(float(lo), want, rel_tol=1e-3)
assert abs(float(err(50, 2)[0])) < 5e-12

ALT = ("A plot of log10 of the absolute error against n from 1 to 50, with the vertical axis from -13 to 0. Three "
       "falling curves. With no correction the error falls slowly from about 0.86 at n = 1 to about 0.02 at n = 50. "
       "With the first correction it falls to about 8e-10 at n = 50. With the second correction it falls to about "
       "7e-13 at n = 50, so that 50 terms give pi to 11 decimals.")


@figure("f12-cnin-madhava", size=(4.25, 2.5), aspect="auto", alt=ALT)
def draw(c):
    c.axes(0, 56, -13, 0.5, xlabel=r"n", ylabel=r"\log_{10}|\mathrm{error}|", xticks=[1, 10, 20, 30, 40, 50],
           yticks=[-12, -9, -6, -3, 0])
    names = {0: "none", 1: "first", 2: "second"}
    for k, col in ((0, "series1"), (1, "series2"), (2, "series3")):
        pts = LOGS[k]
        for a, b in zip(pts, pts[1:]):
            c.segment(a, b, color=col, width=style.VECTOR)
        c.text((50.8, pts[-1][1]), names[k], pos="right", size="footnotesize")
