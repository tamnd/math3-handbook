"""T2, Chapter 7, fig:unth-cubic. The powers of 1 + 2^(1/3) + 4^(1/3) at the real and at the complex embedding.

The program checks that the product of the real value and the square of the complex absolute value is 1.
"""

import cmath
import math

from mhb.figlib import WIDE, figure

T = 2 ** (1 / 3)
W = cmath.exp(2j * math.pi / 3)
E = 1 + T + T * T
Z = 1 + T * W + T * T * W * W
assert int(1000 * E) == 3847 and int(1000 * math.log(E)) == 1347
K = range(-2, 3)
for k in K:
    assert math.isclose(E ** k * abs(Z ** k) ** 2, 1)
L = math.log(E)
X0 = -5.2
ALT = ("On the left a vertical line with five evenly spaced points for the exponents -2 to 2. On the right the complex plane "
       "with five points on circles around 0. The points turn around 0 and lie nearer to 0 for larger exponents.")


@figure("t2-unth-cubic", size=(WIDE * 0.94, 3.3), alt=ALT)
def plot(c):
    c.segment((X0, -3.6), (X0, 3.6), color="ink", width=0.5)
    for k in K:
        c.point((X0, 1.2 * k * L), color="accent", r=2.0)
        c.label((X0, 1.2 * k * L), rf"\varepsilon^{{{k}}}" if k not in (0, 1) else ("1" if k == 0 else r"\varepsilon"),
                pos="right", size="footnotesize", gap=6)
    c.label((X0, 3.6), r"\log", pos="above", size="footnotesize", gap=3)
    c.axes(-3.3, 4.2, -4.0, 4.0, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=(), yticks=(), over=0.3,
           zero="")
    for k in K:
        z = Z ** k
        c.circle((0, 0), abs(z), color="light", width=0.6)
    for k in K:
        z = Z ** k
        c.point((z.real, z.imag), color="accent", r=2.0)
    for k, pos in ((-2, "above"), (-1, "above left"), (0, "above right"), (1, "center")):
        z = Z ** k * (1.47 if k == 1 else 1)  # epsilon between two circles
        c.label((z.real, z.imag), {-2: r"\varepsilon^{-2}", -1: r"\varepsilon^{-1}", 0: "1", 1: r"\varepsilon"}[k], pos=pos,
                size="footnotesize", gap=5)
