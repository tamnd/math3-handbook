"""D1, Chapter 6, fig:rec-ratio. The quotients F_{n+1}/F_n for n = 1 to 12 and the golden ratio.

The quotients 1, 2, 1.5, 1.667, 1.6, 1.625, ... jump above and below the dashed line at phi = 1.618 and close in on
it. The method: the program computes the quotients as fractions, checks that they lie below phi for odd n and above
it for even n, and checks the exact distance |F_{n+1}/F_n - phi| = |psi|^n / F_n of the text, with psi = -1/phi.
"""

import math
from fractions import Fraction

from mhb.figlib import WIDE, figure, style

PHI = (1 + math.sqrt(5)) / 2
PSI = (1 - math.sqrt(5)) / 2
N = 12
F = [0, 1]
while len(F) < N + 2:
    F.append(F[-1] + F[-2])
R = [Fraction(F[n + 1], F[n]) for n in range(1, N + 1)]
for n in range(1, N + 1):
    r = float(R[n - 1])
    assert (r > PHI) == (n % 2 == 0)
    assert abs(abs(r - PHI) - abs(PSI) ** n / F[n]) < 1e-12

ALT = ("Points at n = 1 to 12 for the quotients of consecutive Fibonacci numbers, joined by thin lines: 1, 2, 1.5, "
       "1.67, 1.6, 1.625 and then so close to the dashed line at the golden ratio, about 1.618, that they lie on it.")


@figure("d1-fibonacci-ratio", size=(WIDE, 1.9), aspect="auto", alt=ALT)
def ratio(c):
    c.axes(0, 12.8, 0.8, 2.1, xlabel="n", ylabel="", xticks=list(range(1, 13)), yticks=[1, 1.5, 2],
           yticklabels=["1", "1.5", "2"], origin=(0, 0.8), zero="")
    c.segment((0, PHI), (12.5, PHI), color="muted", width=style.CTRL, dash="dashed")
    c.label((12.5, PHI), r"\phi", pos="above", size="footnotesize")
    pts = [(n, float(R[n - 1])) for n in range(1, N + 1)]
    c.polyline(pts, color="accent", width=style.CTRL)
    for p in pts:
        c.point(p, color="accent", r=1.5)
    c.label((0.2, 2.1), r"F_{n+1} / F_n", pos="right", size="footnotesize")
