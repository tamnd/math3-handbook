"""G8, Chapter 10, fig:scc-bieberbach.

(a) A and B_0 are the rotations of R^3 by 14 degrees about the first and the third axis, and B_{i+1} = A B_i A^-1 B_i^-1. The dots
are |B_i - 1| for i = 0 to 6, where |X| is the largest singular value, and the line is 2^(-i-2).
(b) The vectors (A - 1)^k c for k = 0 to 3 in the plane of the rotation A by 14 degrees, with |A - 1| = 2 sin 7. The arrow number
k is drawn 4^k times too long.
"""

import math

import numpy as np

from g8rcurkit import Plot
from mhb.figlib import FULL, figure

T = math.radians(14)
C, S = math.cos(T), math.sin(T)
A = np.array([[1, 0, 0], [0, C, -S], [0, S, C]])
B = np.array([[C, -S, 0], [S, C, 0], [0, 0, 1]])
NORM = []
for i in range(7):
    NORM.append(np.linalg.norm(B - np.eye(3), 2))
    B = A @ B @ A.T @ B.T
assert abs(NORM[0] - 2 * math.sin(T / 2)) < 1e-9
assert all(x < 2.0 ** (-i - 2) for i, x in enumerate(NORM))
assert all(y <= 2 * NORM[0] * x + 1e-12 for x, y in zip(NORM, NORM[1:]))
print("|B_i - 1|:", [f"{x:.3g}" for x in NORM])
ALT = ("On the left dots that fall along a steep line far below the line of the bound. On the right four arrows of almost the "
       "same length from one point, each turned by about 97 degrees from the one before.")


@figure("g8-scc-bieberbach", size=(FULL, 2.4), panels=2, share=False, ratios=(1.25, 1), alt=ALT)
def picture(a, b):
    p = Plot(a, (0, 6.4), (-6, 0), xlabel="i", ylabel="", W=3.0, H=2.2,
             xticks=[(i, str(i)) for i in range(7)], yticks=[(-k, rf"10^{{-{k}}}" if k else "1") for k in range(0, 7, 2)])
    p.f(lambda x: -(x + 2) * math.log10(2), 0, 6.3, n=2, color="series2", width=1.1)
    p.label((4.2, -6.2 * math.log10(2)), "2^{-i-2}", pos="above right", color="series2")
    for i, x in enumerate(NORM):
        p.dot((i, math.log10(x)), r=1.9, color="series1")
    p.label((3, math.log10(NORM[3])), r"|B_i - 1|", pos="below left", color="series1")
    M = complex(math.cos(T) - 1, math.sin(T))
    v = 1 + 0j
    names = ("c", "4(A - 1)c", "4^2(A - 1)^2c", "4^3(A - 1)^3c")
    for k in range(4):
        z = v * 4 ** k
        b.arrow((0, 0), (z.real, z.imag), color="series1" if k == 0 else "ink", width=1.3)
        b.label((z.real, z.imag), names[k], pos=("above", "above", "below", "right")[k], size="footnotesize",
                color="series1" if k == 0 else "ink")
        v *= M
    b.point((0, 0), r=1.6)
