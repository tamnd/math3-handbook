"""A5, Chapter 4, fig:sepn-normal. Q(cbrt 2) has one root of x^3 - 2, and Q(cbrt 2, omega) has all three.

The roots are theta = 2^(1/3) = 1.2599..., omega theta and omega^2 theta with omega = e^(2 pi i/3). The field
Q(theta) lies in R, so it contains theta and misses the two others. The program checks the roots and that only
theta is real.
"""

import cmath
import math

from mhb.figlib import figure

T = 2 ** (1 / 3)
W = cmath.exp(2j * math.pi / 3)
ROOTS = [T, W * T, W * W * T]
assert all(abs(z ** 3 - 2) < 1e-12 for z in ROOTS)
assert [abs(z.imag) < 1e-12 for z in ROOTS] == [True, False, False]
NAMES = [r"\theta", r"\omega\theta", r"\omega^2\theta"]
# omega theta and omega^2 theta are labelled outside the circle: to their right the labels lay on it.
POS = ["above right", "above left", "below left"]

ALT = ("Two copies of the complex plane with the three cube roots of 2: theta on the positive real axis, omega "
       "theta up and to the left, omega squared theta down and to the left. Left, for Q of the cube root of 2: the "
       "real axis is drawn heavy, theta is a filled dot and the two other roots are hollow grey dots. Right, for Q "
       "of the cube root of 2 and omega: all three roots are filled dots.")


def plane(c, title):
    c.axes(-1.5, 1.7, -1.4, 1.4, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=(), yticks=(),
           zero="", over=0.25)
    c.circle((0, 0), T, color="light", width=0.5, dash="dashed")
    c.label((-1.5, 1.6), title, pos="right")


@figure("a5-sepn-normal", size=(5.3, 2.4), panels=2, share=True, alt=ALT)
def normal(a, b):
    plane(a, r"\mathbb{Q}(\sqrt[3]{2})")
    a.segment((-1.5, 0), (1.7, 0), color="accent", width=1.6)
    for k, (z, nm, pos) in enumerate(zip(ROOTS, NAMES, POS)):
        if k == 0:
            a.point((z.real, z.imag), nm, pos=pos, color="accent", r=2.6, lcolor="ink")
        else:
            a.point((z.real, z.imag), nm, pos=pos, color="muted", hollow=True, r=2.4, lcolor="muted")

    plane(b, r"\mathbb{Q}(\sqrt[3]{2}, \omega)")
    for z, nm, pos in zip(ROOTS, NAMES, POS):
        b.point((z.real, z.imag), nm, pos=pos, color="accent", r=2.6, lcolor="ink")
