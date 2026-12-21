"""N8, Chapter 3, fig:ltwo-isometry. The square wave in L^2(T) and its sequence of coefficients in l^2(Z).

The square wave sign(theta) has energy (1/2pi) int |f|^2 = 1 and coefficients 2/(pi i n) for odd n, 0 for even n.
The right panel shows |f^(n)| = 2/(pi |n|) for |n| <= 15. The program checks the coefficients by a midpoint rule with
20000 points, that sum |f^(n)|^2 = 1, and that the partial sums of sum |f^(n)| pass 4 by |n| = 10^4.
"""

import cmath
import math

from mhb.figlib import FULL, figure

PI = math.pi
M = 20000
MID = [-PI + (i + 0.5) * 2 * PI / M for i in range(M)]


def mod(n):
    return 2 / (PI * abs(n)) if n % 2 else 0.0


for n in range(1, 8):
    c = sum(math.copysign(1.0, t) * cmath.exp(-1j * n * t) for t in MID) / M
    assert abs(c - (2 / (PI * 1j * n) if n % 2 else 0)) < 1e-6
assert abs(sum(mod(n) ** 2 for n in range(-200001, 200002)) - 1) < 1e-5
assert sum(mod(n) for n in range(-10000, 10001)) > 4

ALT = ("Two panels. Left: the square wave on the interval from -pi to pi, -1 on the left half and 1 on the right half. "
       "Right: stems at the odd integers n from -15 to 15 with heights 2/(pi |n|), about 0.64 at n = 1 and -1, "
       "falling slowly; the even n carry nothing.")


@figure("n8-ltwo-isometry", size=(FULL * 0.95, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def isometry(left, right):
    left.axes(-PI - 0.1, PI + 0.5, -1.5, 1.5, xlabel=r"\theta", ylabel="", xticks=[-PI, PI],
              xticklabels=["", r"\pi"], yticks=[-1, 1], over=0.3, zero="", halo=("y-1",))
    left.label((-PI, 0), r"-\pi", pos="above left", size="footnotesize", gap=2.6)
    left.path([(-PI, -1), (0, -1)], color="series1", width=1.2)
    left.path([(0, 1), (PI, 1)], color="series1", width=1.2)
    left.caption = r"$f \in L^2(\mathbb{T})$"
    right.axes(-16.5, 16, 0, 0.75, xlabel="n", ylabel="", xticks=[-15, -1, 1, 15],
               yticks=[2 / PI], yticklabels=[r"\tfrac{2}{\pi}"], over=1.0, zero="", origin=(-16.5, 0))
    for n in range(-15, 16):
        if mod(n) > 0:
            right.segment((n, 0), (n, mod(n)), color="series2", width=0.8)
            right.point((n, mod(n)), r=1.1, color="series2")
    right.caption = r"$(|\hat f(n)|) \in \ell^2(\mathbb{Z})$"
