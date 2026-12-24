"""T8, Chapter 4, fig:dlwt-paths. The paths of integration from 0 to the exponents, in the disc of radius sqrt2.

The exponents are the four numbers +-1 +- i and the three cube roots of 2. The program checks that the largest absolute
value is sqrt2.
"""

from cmath import exp, pi
from math import sqrt

from mhb.figlib import figure

C = 2 ** (1 / 3)
W = exp(2j * pi / 3)
Z = [(1 + 1j, "1 + i", "above right"), (-1 + 1j, "-1 + i", "above left"), (-1 - 1j, "-1 - i", "below left"),
     (1 - 1j, "1 - i", "below right"), (complex(C), r"\sqrt[3]{2}", "above left"),
     (C * W, "", ""), (C * W * W, "", "")]
R = max(abs(z) for z, _, _ in Z)
assert abs(R - sqrt(2)) < 1e-12 and all(abs(z ** 3 - 2) < 1e-12 for z, _, _ in Z[4:])

ALT = ("A disc of radius sqrt 2 around 0. Segments go from 0 to the four points 1 + i, -1 + i, -1 - i, 1 - i on the circle and to "
       "the three cube roots of 2 inside the disc.")


@figure("t8-dlwt-paths", size=(3.2, 2.9), alt=ALT)
def plot(c):
    c.view(-2.2, 2.2, -1.75, 1.75)
    c.circle((0, 0), R, color="muted", width=0.6, dash="dashed")
    for k, (z, t, pos) in enumerate(Z):
        col = "series1" if k < 4 else "series2"
        p = (z.real, z.imag)
        c.arrow((0, 0), p, color=col, width=0.8)
        c.point(p, color=col, r=1.8)
        if t:
            c.label(p, t, pos=pos, color=col, size="footnotesize")
    c.point((0, 0), color="ink", r=2.2)
    c.label((0, 0), "0", pos="below", size="footnotesize", gap=5)
