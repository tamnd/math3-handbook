"""S24, Chapter 8, fig:sql-e-speed (05-sql-e.md).

Two sequences that tend to e, and how fast. The height is log10 of the error. The error e - (1 + 1/n)^n is about
e/(2n): it falls by one decimal when n is multiplied by 10, and at n = 20 it is still 0.065. The error e - s_n of the
sums s_n = 1 + 1 + 1/2! + ... + 1/n! is below 1/(n! n), and at n = 12 it is about 2 * 10^-10.
"""
import math

from mhb.figlib import WIDE, figure

E = math.e
ERR_A = [(n, E - (1 + 1 / n) ** n) for n in range(1, 21)]
S = [sum(1 / math.factorial(k) for k in range(n + 1)) for n in range(13)]
ERR_S = [(n, E - S[n]) for n in range(1, 13)]
assert all(0 < d < 1 / (math.factorial(n) * n) for n, d in ERR_S)
assert abs(ERR_A[19][1] - 0.0650) < 5e-4
assert all(abs(n * d - E / 2) < 0.15 for n, d in ERR_A if n >= 10)

ALT = ("Axes with n from 0 to 20 and a logarithmic height from 10 to the power -10 to 1. A row of dots for the error of "
       "(1 + 1/n) to the n falls slowly, from about 0.7 to about 0.065. A second row for the error of the sums of 1/k! "
       "falls steeply, below 10 to the power -9 by n = 12.")


@figure("s24-sql-e-speed", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def speed(c):
    c.axes(0, 21, -10.3, 0.4, xlabel="n", ylabel="", xticks=[5, 10, 15, 20], yticks=[0, -2, -4, -6, -8, -10],
           yticklabels=["1", "10^{-2}", "10^{-4}", "10^{-6}", "10^{-8}", "10^{-10}"], over=1.0, zero="",
           origin=(0, 0), xticklabels=["", "", "", ""])
    for x in (5, 10, 15, 20):   # above the axis: the upper error curve runs just under it
        c.label((x, 0), str(x), pos="above", size="footnotesize", gap=2.6)
    pa = [(n, math.log10(d)) for n, d in ERR_A]
    ps = [(n, math.log10(d)) for n, d in ERR_S]
    c.path(pa, color="ink", width=0.7)
    c.path(ps, color="accent", width=0.7)
    for p in pa:
        c.point(p, color="ink", r=1.3)
    for p in ps:
        c.point(p, color="accent", r=1.3)
    c.label(pa[-1], "e - \\left(1 + \\frac{1}{n}\\right)^n", pos="below left", size="footnotesize")
    c.label(ps[7], "e - s_n", pos="left", size="footnotesize", color="accent")
