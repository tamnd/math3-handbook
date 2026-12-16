"""N5, Chapter 6, fig:res-rectangle.

The rectangle with the vertices -R, R, R + ib and -R + ib, with R = 3 and b = 0.8, run counterclockwise. On the
vertical sides |e^{-z^2}| <= e^{-R^2 + b^2} = 2.3e-4. The integral along the top side is e^{b^2} = 1.896 times the
Fourier integral of the Gaussian at xi = 2b = 1.6.

The method: the program checks the bound on the vertical sides by sampling, and checks that the integral of
e^{-(x + ib)^2} over [-R, R] is close to sqrt(pi), the integral along the bottom side.
"""

import cmath
import math

from mhb.figlib import FULL, figure

R, B = 3.0, 0.8
SIDE = max(abs(cmath.exp(-complex(s * R, B * k / 100) ** 2)) for s in (-1, 1) for k in range(101))
assert abs(SIDE - math.exp(-R * R + B * B)) < 1e-12 and abs(SIDE - 2.3e-4) < 1e-5
assert abs(math.exp(B * B) - 1.896) < 5e-4 and abs(2 * B - 1.6) < 1e-12
N = 6000
top = sum(cmath.exp(-complex(-R + 2 * R * (k + 0.5) / N, B) ** 2) for k in range(N)) * 2 * R / N
bottom = sum(math.exp(-(-R + 2 * R * (k + 0.5) / N) ** 2) for k in range(N)) * 2 * R / N
assert abs(top - bottom) < 1e-3 and abs(bottom - math.sqrt(math.pi)) < 1e-3
FOURIER = sum(math.exp(-x * x) * math.cos(1.6 * x) for x in (-R + 2 * R * (k + 0.5) / N for k in range(N))) * 2 * R / N
assert abs(math.exp(B * B) * FOURIER - top.real) < 1e-3

ALT = ("A shaded rectangle with the corners -3, 3, 3 + 0.8i and -3 + 0.8i, with arrows that run counterclockwise: "
       "right along the real axis, up the right side, left along the top side and down the left side.")


@figure("n5-res-rectangle", size=(FULL * 0.6, 1.25), aspect="equal", alt=ALT)
def rectangle(c):
    c.view(-3.9, 3.9, -0.45, 1.65)
    c.axes(-3.5, 3.5, 0, 1.2, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=[-3, 3],
           xticklabels=["-R", "R"], yticks=[], zero="")
    box = [(-R, 0), (R, 0), (R, B), (-R, B)]
    c.region(box, color="accent", k=0.85)
    c.curve(box + [box[0]], color="accent")
    c.arrow((-1.4, 0), (-0.6, 0), color="accent")
    c.arrow((R, B / 2 - 0.1), (R, B / 2 + 0.1), color="accent")
    c.arrow((1.4, B), (0.6, B), color="accent")
    c.label((-R, B), "-R + ib", pos="above", size="footnotesize")
    c.label((R, B), "R + ib", pos="above", size="footnotesize")
    c.arrow((-R, B / 2 + 0.1), (-R, B / 2 - 0.1), color="accent")
