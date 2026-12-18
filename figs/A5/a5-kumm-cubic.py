"""A5, Chapter 8, fig:kumm-cubic. The steps of Cardano's formula beside the chain S_3 > A_3 > 1.

The tower K < K(delta) < L of a cubic with group S_3 has degrees 2 and 3, matching the indices of S_3 > A_3 > 1. The
first step adjoins delta = sqrt(-4p^3 - 27q^2). After omega is adjoined, the second takes the cube root r_1, which
reaches L(omega). The program checks
the identity delta^2 = -4p^3 - 27q^2 for x^3 - 15x - 4 and the cube r_1^3 = (-27q + 3(omega - omega^2) delta)/2 for
r_1 = x_1 + omega x_2 + omega^2 x_3, with the roots in the order used by the text.
"""

import cmath
import math

from mhb.figlib import figure

p, q = -15, -4
X = [4, -2 + math.sqrt(3), -2 - math.sqrt(3)]
assert all(abs(x ** 3 + p * x + q) < 1e-9 for x in X)
D = (X[0] - X[1]) * (X[0] - X[2]) * (X[1] - X[2])
assert abs(D * D - (-4 * p ** 3 - 27 * q ** 2)) < 1e-6
W = cmath.exp(2j * math.pi / 3)
R1 = X[0] + W * X[1] + W * W * X[2]
assert abs(R1 ** 3 - (-27 * q + 3 * (W - W * W) * D) / 2) < 1e-6

ALT = ("Two chains side by side, joined by double arrows. Left: S 3 at the bottom, A 3 in the middle and 1 at the "
       "top, with indices 2 and 3. Right: K at the bottom, K of delta in the middle and L at the top, with degrees 2 "
       "and 3. Beside the lower step: delta is the square root of minus 4 p cubed minus 27 q squared. Beside the upper "
       "step: after omega is adjoined, r 1 is the cube root of minus 27 q plus 3 times omega minus omega squared "
       "times delta, over 2, which lies in L of omega.")

GROUPS = [r"S_3", r"A_3", r"1"]
FIELDS = [r"K", r"K(\delta)", r"L"]
STEPS = [(r"2", r"\delta = \sqrt{-4p^3 - 27q^2}"),
         (r"3", r"r_1 = \sqrt[3]{\bigl(-27q + 3(\omega - \omega^2)\delta\bigr)/2}\ \text{after } \omega\text{, in } L(\omega)")]


@figure("a5-kumm-cubic", size=(5.3, 2.0), alt=ALT)
def cubic(c):
    xg, xf = -1.9, -0.6
    for k in range(3):
        c.label((xg, k), GROUPS[k], pos="center", size="footnotesize")
        c.label((xf, k), FIELDS[k], pos="center", size="footnotesize")
        c.arrow((xg + 0.3, k), (xf - 0.4, k), color="muted", width=0.4, both=True)
    for k, (n, note) in enumerate(STEPS):
        for x in (xg, xf):
            c.segment((x, k + 0.22), (x, k + 0.78), color="accent", width=0.6)
            c.label((x, k + 0.5), n, pos="left", size="scriptsize", color="accent")
        c.label((xf + 0.3, k + 0.5), note, pos="right", size="scriptsize", color="ink")
    c.view(-2.3, 4.2, -0.3, 2.3)
