"""T3, Chapter 6, fig:anzr-borel. Three circles in the unit disc and their images under f(z) = 2z/(1 + z).

The program checks that f maps the unit disc into Re w < 1, that the image of the circle of radius r is the circle with
the diameter from -2r/(1 - r) to 2r/(1 + r), and that |f| is at most 2r/(1 - r) on it."""

import cmath
import math

from mhb.figlib import FULL, figure

RADII, DASH = (0.25, 0.5, 0.7), ("solid", "dashed", "dotted")


def f(z):
    return 2 * z / (1 + z)


def image(r):
    """The centre and the radius of the image of |z| = r."""
    a, b = f(-r), f(r)
    return (a + b) / 2, (b - a) / 2


for r in RADII:
    m, R = image(r)
    for k in range(360):
        w = f(r * cmath.exp(2j * math.pi * k / 360))
        assert abs(abs(w - m) - R) < 1e-12 and w.real < 1 and abs(w) <= 2 * r / (1 - r) + 1e-12
assert f(-0.5) == -2 and abs(f(-0.9) + 18) < 1e-12
ALT = ("Two panels. Left: the unit disc with three circles about 0, of the radii 0.25 (solid), 0.5 (dashed) and 0.7 "
       "(dotted). A dot marks the point minus one half on the middle circle. Right: the half-plane to the left of the "
       "vertical line through 1 is shaded. The three images are circles around 0 that are not centred at 0. They cross "
       "the real axis at -0.67 and 0.4, at -2 and 0.67, and at -4.67 and 0.82. The dot is now at -2, the point of the "
       "middle circle that is farthest from 0.")


@figure("t3-anzr-borel", size=(FULL, 2.4), panels=2, share=False, aspect="equal", ratios=(1, 1.25), alt=ALT)
def borel(a, b):
    a.circle((0, 0), 1, fill="accent!15", color=None)
    a.axes(-1.12, 1.12, -1.12, 1.12, xlabel="", ylabel="", xticks=[-1, 1], yticks=[-1, 1], over=0.08, zero="",
           bare=("x-1", "x1", "y-1", "y1"))
    for p, text, pos in (((1, 0), "1", "below right"), ((-1, 0), "-1", "below left"), ((0, 1), "1", "above right"),
                         ((0, -1), "-1", "below right")):
        a.label(p, text, pos=pos, size="footnotesize")
    a.circle((0, 0), 1, color="muted", width=0.7)
    b.region([(-5.2, -3.1), (1, -3.1), (1, 3.1), (-5.2, 3.1)], k=0.85)
    b.segment((1, -3.1), (1, 3.1), color="muted", width=0.7)
    b.axes(-5.2, 1.5, -3.1, 3.1, xlabel="", ylabel="", xticks=[-4, -2], yticks=[-2, 2], over=0.2, zero="", bare="x-2")
    b.label((-2, 0), "-2", pos="below left", size="footnotesize", gap=4)
    b.label((1, 0), "1", pos="below right", size="footnotesize")
    for r, dash in zip(RADII, DASH, strict=True):
        a.circle((0, 0), r, color="accent", dash=dash, width=1.2)
        m, R = image(r)
        b.circle((m, 0), R, color="accent", dash=dash, width=1.2)
    a.point((-0.5, 0), color="ink", r=2.0)
    b.point((-2, 0), color="ink", r=2.0)
