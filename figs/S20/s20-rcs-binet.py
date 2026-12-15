"""S20, Chapter 7, fig:rcs-binet (05-rcs-golden.md).

For n = 1 to 10, the distance phi^n / sqrt 5 - F_n. The numbers n stand under the picture. The Fibonacci numbers sit on the line at height 0 as small squares,
and the dots are at the heights of the distances, which are psi^n / sqrt 5. The code checks that the distances change
sign at each step, that they get smaller, and that they are all less than 1/2 in size.
"""
from math import sqrt

from mhb.figlib import FULL, figure

PHI, PSI = (1 + sqrt(5)) / 2, (1 - sqrt(5)) / 2
F = [0, 1, 1]
while len(F) < 12:
    F.append(F[-1] + F[-2])
D = [PHI ** n / sqrt(5) - F[n] for n in range(1, 11)]
assert all(abs(d - PSI ** n / sqrt(5)) < 1e-9 for n, d in enumerate(D, 1))
assert all(d1 * d2 < 0 and abs(d2) < abs(d1) for d1, d2 in zip(D, D[1:])) and max(map(abs, D)) < 0.5
HX, HY = 0.06, 0.013


@figure("s20-rcs-binet", size=(FULL * 0.8, 1.6), aspect="auto", alt="A horizontal axis with n from 1 to 10 and a vertical scale from minus 0.3 to 0.3. Small squares sit on the axis at each n and stand for the Fibonacci numbers. A dot above or below each square marks phi to the n over root 5. The first dot is about 0.28 below, the second about 0.17 above, then 0.11 below, and so on, closer and closer to the squares.")
def binet(c):
    c.axes(0, 10.4, -0.3, 0.22, xlabel="n", ylabel="", xticks=(),
           yticks=[-0.2, 0.2], yticklabels=["-0.2", "0.2"], zero="")
    for n, d in enumerate(D, 1):
        c.segment((n, 0), (n, d), color="accent!50", width=0.8)
        c.region([(n - HX, -HY), (n + HX, -HY), (n + HX, HY), (n - HX, HY)], color="ink", k=0.0)
        c.point((n, d), color="accent", r=2.3)
        c.label((n, -0.31), str(n), pos="below", size="footnotesize")
