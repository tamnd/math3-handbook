"""N5, Chapter 9, fig:conf-angles.

The horizontal line through a = 1 + 0.5i and the line through a at the angle pi/3, with their images under z^2,
which are parabolas through a^2 = 0.75 + i. The tangents at a^2 have the directions arg f'(a) = 0.464 and
0.464 + pi/3, so the image curves meet at the angle pi/3.

The method: the program computes the tangent directions of the image curves by difference quotients and checks
the two directions and the angle between them.
"""

import cmath
import math

from mhb.figlib import FULL, figure

A = 1 + 0.5j
D1, D2 = 1, cmath.exp(1j * math.pi / 3)


def f(z):
    return z * z


h = 1e-6
t1 = (f(A + h * D1) - f(A - h * D1)) / (2 * h)
t2 = (f(A + h * D2) - f(A - h * D2)) / (2 * h)
assert abs(A * A - (0.75 + 1j)) < 1e-12
assert abs(cmath.phase(t1) - 0.464) < 5e-4 and abs(cmath.phase(t1) - math.atan(0.5)) < 1e-6
assert abs(cmath.phase(t2 / t1) - math.pi / 3) < 1e-6
T = [k / 100 - 1 for k in range(201)]
L1 = [A + t * 0.8 * D1 for t in T]
L2 = [A + t * 0.6 * D2 for t in T]

ALT = ("Left: two lines through the point 1 + 0.5i, one horizontal and one at 60 degrees. Right: their images under "
       "z squared, two parabola arcs through 0.75 + i that cross at the same angle of 60 degrees.")


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("n5-conf-angles", size=(FULL, 1.9), panels=2, share=False, aspect="equal", alt=ALT)
def angles(a, b):
    a.view(-0.3, 2.35, -0.3, 1.45)
    halo_axes(a, 0, 1.9, 0, 1.05, xlabel="x", ylabel="y", xticks=[1], yticks=[], zero="0")
    a.curve([(z.real, z.imag) for z in L1], color="accent")
    a.curve([(z.real, z.imag) for z in L2], color="ink")
    a.angle((A.real, A.imag), (A.real + 1, A.imag), (A.real + D2.real, A.imag + D2.imag), label=r"\frac{\pi}{3}")
    a.point((A.real, A.imag), label="a", pos="above left")
    a.caption = "two lines through $a$"
    b.view(-0.6, 3.65, -0.35, 2.85)
    halo_axes(b, -0.3, 3.2, -0.2, 2.45, xlabel="u", ylabel="v", xticks=[1, 2, 3], yticks=[1, 2], zero="")
    b.curve([(f(z).real, f(z).imag) for z in L1], color="accent")
    b.curve([(f(z).real, f(z).imag) for z in L2], color="ink")
    w = f(A)
    b.angle((w.real, w.imag), (w.real + t1.real, w.imag + t1.imag), (w.real + t2.real, w.imag + t2.imag),
            label=r"\frac{\pi}{3}")
    b.point((w.real, w.imag), label="a^2", pos="below right")
    b.caption = "their images under $z^2$"
