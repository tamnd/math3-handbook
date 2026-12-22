"""N8, Chapter 9, fig:fagr-count. The multiplications of the direct sum and of the radix-2 transform.

For N = 2^n with n = 2, ..., 20 the direct sum takes N^2 complex multiplications and the radix-2 transform takes
(N/2) n of them, one for each butterfly. The program counts the second number by the recursion M(2m) = 2 M(m) + m and
checks 5120 against 1048576 for N = 1024, and the quotient 104857.6 for N = 2^20. The heights are the logarithms to
base 10.
"""

import math

from mhb.figlib import FULL, figure

M = {1: 0}
for n in range(1, 21):
    M[2 ** n] = 2 * M[2 ** (n - 1)] + 2 ** (n - 1)
assert all(M[2 ** n] == 2 ** n * n // 2 for n in range(21))
assert M[1024] == 5120 and 1024 ** 2 == 1048576 and abs(4 ** 20 / M[2 ** 20] - 104857.6) < 1e-6

ALT = ("Two rows of points over the exponents 2 to 20 of N = 2 to the n, on a logarithmic scale. The points of N squared "
       "rise on a straight line to about 10 to the 12. The points of N over 2 times n rise about half as fast, to about 10 "
       "to the 7. At n = 10 a dashed segment joins 5120 on the lower row to 1048576 on the upper row.")


@figure("n8-fagr-count", size=(FULL * 0.85, 2.4), aspect="auto", alt=ALT)
def count(c):
    c.axes(0, 20, 0, 12.5, xlabel=r"n = \log_2 N", ylabel="", xticks=[5, 10, 15, 20], yticks=[3, 6, 9, 12], over=0.6,
           zero="", yticklabels=["10^3", "10^6", "10^9", "10^{12}"])
    top = [(n, 2 * n * math.log10(2)) for n in range(2, 21)]
    low = [(n, math.log10(M[2 ** n])) for n in range(2, 21)]
    c.polyline(top, color="series1", width=0.8)
    c.polyline(low, color="series2", width=0.8)
    c.points(top, color="series1", r=1.5)
    c.points(low, color="series2", r=1.5, hollow=True)
    c.segment(low[8], top[8], color="muted", width=0.7, dash="dashed")
    c.label(top[8], "1048576", pos="above left", size="scriptsize", gap=3)
    c.label(low[8], "5120", pos="below right", size="scriptsize", gap=3)
    c.label(top[15], "N^2", pos="above left", size="footnotesize", color="series1", gap=3)
    c.label(low[15], r"\tfrac{N}{2} \log_2 N", pos="below right", size="footnotesize", color="series2", gap=3)
