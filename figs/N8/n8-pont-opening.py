"""N8, Chapter 10, fig:pont-opening. The real part of one wave on each of the four groups.

cos(2 pi x xi) on R with xi = 3/4, cos(3 theta) on the circle, cos(n pi/5) on Z, and cos(2 pi j k/8) on Z/8Z with k = 3.
The program checks chi(x + y) = chi(x) chi(y) for the four waves.
"""

import cmath
import math

from mhb.figlib import FULL, figure

PI = math.pi


def line(x):
    return cmath.exp(2j * PI * x * 0.75)


def circle(t):
    return cmath.exp(3j * t)


def integers(n):
    return cmath.exp(1j * n * PI / 5)


def finite(j):
    return cmath.exp(2j * PI * 3 * (j % 8) / 8)


for x, y in ((0.3, 1.1), (-0.7, 2.4)):
    assert abs(line(x + y) - line(x) * line(y)) < 1e-12
    assert abs(circle(x + y) - circle(x) * circle(y)) < 1e-12
for a, b in ((3, 4), (7, 6)):
    assert abs(integers(a + b) - integers(a) * integers(b)) < 1e-12
    assert abs(finite(a + b) - finite(a) * finite(b)) < 1e-12
assert abs(circle(2 * PI) - 1) < 1e-12

ALT = ("Four panels. Top left: a cosine on the line with three periods on an interval of length 4. Top right: a cosine "
       "with three periods between the angles -pi and pi. Bottom left: dots over the integers from -10 to 10 that "
       "follow a cosine of period 10. Bottom right: eight dots over 0 to 7 with the heights 1, -0.71, 0, 0.71, -1, "
       "0.71, 0, -0.71.")


@figure("n8-pont-opening", size=(FULL * 0.95, 2.9), panels=4, cols=2, share=False, aspect="auto", alt=ALT)
def opening(a, b, c, d):
    a.axes(-2, 2, -1.1, 1.1, xlabel="", ylabel="", xticks=[-2, 2], yticks=[-1, 1], over=0.2)
    a.label((2.2, 0), "x", pos="right")
    a.function(lambda x: line(x).real, -2, 2, n=300)
    b.axes(-3.7, PI, -1.1, 1.1, xlabel="", ylabel="", xticks=[-PI, 0, PI], xticklabels=[r"-\pi", "0", r"\pi"],
           yticks=[-1, 1], over=0.3, origin=(-3.7, 0), zero="")
    b.label((PI + 0.3, 0), r"\theta", pos="right")
    b.function(lambda t: circle(t).real, -PI, PI, n=300)
    c.axes(-12.5, 10, -1.1, 1.1, xlabel="", ylabel="", xticks=[-10, 0, 10], yticks=[-1, 1], over=1, origin=(-12.5, 0),
           zero="")
    c.label((11, 0), "n", pos="right")
    for n in range(-10, 11):
        p = (n, integers(n).real)
        c.segment((n, 0), p, color="accent", width=0.6)
        c.point(p, color="accent")
    d.axes(0, 7, -1.1, 1.1, xlabel="", ylabel="", xticks=[2, 6], yticks=[-1, 1], over=0.4)
    d.label((7.4, 0), "j", pos="right")
    for j in range(8):
        p = (j, finite(j).real)
        d.segment((j, 0), p, color="accent", width=0.6)
        d.point(p, color="accent")
