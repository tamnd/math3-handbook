"""A5, Chapter 4, fig:sepn-not-transitive. Normal over normal need not be normal.

Q < Q(sqrt 2) < Q(2^(1/4)): each step has degree 2 and is normal, but Q(2^(1/4))/Q has degree 4 and is not normal,
since x^4 - 2 has the roots +-i 2^(1/4) outside R. Its normal closure Q(2^(1/4), i) has degree 8 over Q. The program
checks that (2^(1/4))^2 = sqrt 2 and that x^4 - 2 has exactly two real roots.
"""

import cmath

from mhb.figlib import figure

D = 2 ** 0.25
assert abs(D * D - 2 ** 0.5) < 1e-12
ROOTS = [D * 1j ** k for k in range(4)]
assert all(abs(z ** 4 - 2) < 1e-12 for z in ROOTS)
assert sum(abs(z.imag) < 1e-12 for z in ROOTS) == 2
assert abs(cmath.sqrt(-1) - 1j) < 1e-15

ALT = ("A vertical tower of four boxes: Q, Q of root 2, Q of the fourth root of 2, and at the top Q of the fourth "
       "root of 2 and i. The two lower steps are marked 2, normal, and the top step is marked 2. On the left a "
       "dashed arc from Q to Q of the fourth root of 2 is marked 4, not normal. On the right an arc from Q to the "
       "top box is marked 8, normal: the normal closure.")

NAMES = [r"\mathbb{Q}", r"\mathbb{Q}(\sqrt{2})", r"\mathbb{Q}(\sqrt[4]{2})", r"\mathbb{Q}(\sqrt[4]{2}, i)"]
HALF = [0.3, 0.6, 0.6, 0.8]
H = 0.25


@figure("a5-sepn-not-transitive", size=(4.6, 2.9), alt=ALT)
def tower(c):
    ys = [0, 1.1, 2.2, 3.3]
    for k, lab in enumerate((r"2,\ \text{normal}", r"2,\ \text{normal}", "2")):
        c.segment((0, ys[k] + H), (0, ys[k + 1] - H), color="ink", width=0.6)
        c.label((0, (ys[k] + ys[k + 1]) / 2), lab, pos="right", size="footnotesize")
    for y, name, w in zip(ys, NAMES, HALF):
        c.rounded_rect(-w, y - H, w, y + H, 0.1, color="ink", width=0.6, fill="white")
        c.label((0, y), name, pos="center")
    c.path([(-0.35, ys[0]), (-1.3, 0.6), (-1.3, 1.6), (-0.65, ys[2])], color="accent", width=0.8, dash="dashed",
           smooth=True, arrow="->")
    c.label((-1.62, 1.1), r"4,\ \text{not normal}", pos="left", size="footnotesize", color="accent")
    c.path([(0.35, ys[0]), (2.1, 0.8), (2.1, 2.5), (0.85, ys[3])], color="ink", width=0.7, smooth=True, arrow="->")
    c.label((2.42, 1.65), r"8,\ \text{normal}", pos="right", size="footnotesize")
    c.label((0.85, ys[3]), r"\text{normal closure}", pos="right", size="footnotesize", gap=6)
