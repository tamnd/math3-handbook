"""N13, Chapter 10, fig:hos-opening. The curve F(u), the integral of exp(i t^2) over [0, u], for -6 <= u <= 6.

The program computes F by the rule of Simpson. It checks the limit point sqrt(pi)/2 exp(i pi/4) with the bound 1/u of the text, and
the distance sqrt(pi) of the two limit points.
"""

import cmath
import math

from mhb.figlib import FULL, figure

H = 0.01
UMAX = 6
LIMIT = math.sqrt(math.pi) / 2 * cmath.exp(1j * math.pi / 4)


def wave(t):
    return cmath.exp(1j * t * t)


F = [0j]
for i in range(round(UMAX / H)):
    F.append(F[-1] + H / 6 * (wave(i * H) + 4 * wave((i + 0.5) * H) + wave((i + 1) * H)))
assert all(abs(F[i] - LIMIT) <= 1 / (i * H) for i in range(50, len(F)))
assert abs(F[-1] - LIMIT) < 0.09 and abs(2 * abs(LIMIT) - math.sqrt(math.pi)) < 1e-12

ALT = ("A curve in the plane with the shape of a long S. It is almost straight near the point 0. At the upper right and at the lower "
       "left end it winds around a marked point in smaller and smaller circles.")


@figure("n13-hos-opening", size=(FULL * 0.62, 2.7), alt=ALT)
def opening(c):
    c.axes(-1.1, 1.1, -1.05, 1.05, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=[], yticks=[], zero="", over=0.12)
    c.curve([(-z.real, -z.imag) for z in reversed(F)] + [(z.real, z.imag) for z in F[1:]], color="accent", width=0.6)
    c.point((0, 0), "0", pos="below right")
    c.point((LIMIT.real, LIMIT.imag))
    c.point((-LIMIT.real, -LIMIT.imag))
    c.label((0.93, 0.93), r"\tfrac{\sqrt\pi}{2} \, e^{i\pi/4}", pos="right")
    c.label((-0.93, -0.93), r"-\tfrac{\sqrt\pi}{2} \, e^{i\pi/4}", pos="left")
