"""S20, Chapter 7, fig:rcs-ratios (05-rcs-golden.md).

The ratios F_(n+1) / F_n for n = 1 to 12 as dots, joined by thin lines, with a dashed line at phi = (1 + sqrt 5)/2.
The code checks that the ratios lie above phi for even n and below it for odd n, and that each is nearer to phi than
the one before.
"""
from math import sqrt

from mhb.figlib import FULL, figure

PHI = (1 + sqrt(5)) / 2
F = [0, 1, 1]
while len(F) < 15:
    F.append(F[-1] + F[-2])
R = [F[n + 1] / F[n] for n in range(1, 13)]
assert all((r > PHI) == (n % 2 == 0) for n, r in enumerate(R, 1))
assert all(abs(b - PHI) < abs(a - PHI) for a, b in zip(R, R[1:]))
Y0 = 0.9


@figure("s20-rcs-ratios", size=(FULL * 0.8, 1.8), aspect="auto", alt="Axes with n from 1 to 12 and the ratio from 1 to 2. A dashed horizontal line is at about 1.618 and is marked phi. The dots start at 1 and 2, then 1.5, 1.667, 1.6 and so on. They zigzag above and below the dashed line and come closer to it at each step.")
def ratios(c):
    c.axes(0, 12.4, Y0, 2.1, xlabel="n", ylabel="", origin=(0, Y0), zero="", xticks=[1, 2, 4, 6, 8, 10, 12],
           yticks=[1, 1.5, 2], yticklabels=["1", "1.5", "2"])
    c.segment((0, PHI), (12.4, PHI), color="muted", dash="dashed")
    c.label((12.4, PHI), r"\phi", pos="right", size="footnotesize")
    c.path([(n, r) for n, r in enumerate(R, 1)], color="accent!40", width=0.6)
    for n, r in enumerate(R, 1):
        c.point((n, r), color="accent", r=2.2)
