"""N8, Chapter 10, fig:pont-scalings. Haar measures of five cases and their dual measures.

Left: 1 on R, 1/(2 pi) on T with respect to d theta, 1 at each point of Z and of Z/8Z, and 1/8 at each point of Z/8Z. Right:
the dual measures 1 on R, 1 on Z, 1/(2 pi) on T, 1/8 and 1 on Z/8Z. The program checks inversion in each case with an
integral: a Gaussian on R, a trigonometric polynomial for T and Z, and a function on Z/8Z.
"""

import cmath
import math

from mhb.figlib import FULL, figure

PI = math.pi
R, T, Z, F = r"\mathbb{R}", r"\mathbb{T}", r"\mathbb{Z}", r"\mathbb{Z}/8\mathbb{Z}"
ONE, CIRC, EIGHTH = (1.0, "1"), (1 / (2 * PI), r"\frac{1}{2\pi}"), (1 / 8, r"\frac18")
CASES = [(R, ONE, R, ONE), (T, CIRC, Z, ONE), (Z, ONE, T, CIRC), (F, ONE, F, EIGHTH), (F, EIGHTH, F, ONE)]

h = 0.05
GRID = [j * h for j in range(-120, 121)]
hat = [sum(math.exp(-PI * x * x) * math.cos(2 * PI * x * y) for x in GRID) * h for y in GRID]
assert abs(sum(v * math.cos(2 * PI * 0.3 * y) for v, y in zip(hat, GRID)) * h - math.exp(-PI * 0.09)) < 1e-10
SEQ = {-1: 2.0, 0: 1.0, 2: -0.5}
ANGLES = [2 * PI * j / 64 for j in range(64)]
for m in range(-3, 4):
    v = sum(sum(c * cmath.exp(-1j * n * t) for n, c in SEQ.items()) * cmath.exp(1j * m * t) for t in ANGLES)
    assert abs(v * (2 * PI / 64) * CIRC[0] - SEQ.get(m, 0.0)) < 1e-12
VALS = [1.0, 0.5, -2.0, 0.25, 3.0, 0.0, 1.5, -1.0]
for (_, (a, _), _, (b, _)) in CASES[3:]:
    ft = [a * sum(v * cmath.exp(-2j * PI * j * k / 8) for j, v in enumerate(VALS)) for k in range(8)]
    for j, v in enumerate(VALS):
        assert abs(b * sum(c * cmath.exp(2j * PI * j * k / 8) for k, c in enumerate(ft)) - v) < 1e-12

ALT = ("Two panels of horizontal bars. Left, from the top: the line 1, the circle 1/(2 pi), the integers 1, the group "
       "of eight elements 1, and the same group 1/8. Right, the dual measures in the same order: the line 1, the "
       "integers 1, the circle 1/(2 pi), the group of eight elements 1/8, and the same group 1.")


@figure("n8-pont-scalings", size=(FULL * 0.95, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def scalings(left, right):
    for c, side in ((left, 0), (right, 2)):
        c.view(-0.45, 1.25, -5.0, 0.05)
        c.segment((0, -4.9), (0, 0), color="muted", width=0.7)
        for row, case in enumerate(CASES):
            y = -row - 0.5
            name, (value, tex) = case[side], case[side + 1]
            c.region([(0, y - 0.27), (value, y - 0.27), (value, y + 0.27), (0, y + 0.27)],
                     color="accent" if side else "ink", edge="accent" if side else "ink", width=0.7)
            c.label((0, y), name, pos="left", size="footnotesize")
            c.label((value, y), tex, pos="right", size="footnotesize")
