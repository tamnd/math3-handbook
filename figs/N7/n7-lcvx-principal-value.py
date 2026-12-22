"""N7, Chapter 12, fig:lcvx-principal-value. The function 1/x with a gap, and phi(x)/x for a test function.

Left: 1/x on [-2, 2] without (-eps, eps), eps = 0.2. Right: phi(x)/x with phi(x) = psi((x - 0.3)/1.5), where psi
is the bump of the chapter, so phi has support [-1.2, 1.8] and phi(0) > 0. The two shaded areas, over
[-1.2, -eps] and [eps, 1.8], have opposite signs. The program computes both areas by Simpson's rule and checks that
their sum is near the principal value, computed from the integral of (phi(x) - phi(-x))/x over (0, 1.8).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

EPS = 0.2
A, B = -1.2, 1.8


def psi(x):
    return math.exp(-1 / (1 - x * x)) if abs(x) < 1 else 0.0


def phi(x):
    return psi((x - 0.3) / 1.5)


def simpson(f, a, b, n=2000):
    h = (b - a) / n
    s = f(a) + f(b) + sum((4 if k % 2 else 2) * f(a + k * h) for k in range(1, n))
    return s * h / 3


LEFT = simpson(lambda x: phi(x) / x, A, -EPS)
RIGHT = simpson(lambda x: phi(x) / x, EPS, B)
PV = simpson(lambda x: (phi(x) - phi(-x)) / x if x > 0 else 0.0, 1e-9, B, 4000)
TAIL = simpson(lambda x: (phi(x) - phi(-x)) / x, 1e-9, EPS, 400)
assert LEFT < 0 < RIGHT and phi(0) > 0.2
assert abs(LEFT + RIGHT + TAIL - PV) < 1e-8
YMAX = 2.0

ALT = ("Two panels. Left: the two branches of the hyperbola 1/x for x from -2 to 2, with the part over a short "
       "interval around 0 removed, so each branch ends at a height of 5 or -5 cut off at the frame. Right: the "
       "graph of a test function divided by x, again with the short interval around 0 removed. Left of the gap "
       "the curve is below the axis and the area between it and the axis is shaded; right of the gap it is above "
       "the axis and that area is shaded too.")


@figure("n7-lcvx-principal-value", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def principal_value(a, b):
    a.axes(-2, 2, -YMAX * 2.5, YMAX * 2.5, xlabel="x", ylabel="", xticks=[-1, -EPS, EPS, 1],
           xticklabels=["-1", r"-\varepsilon", r"\varepsilon", "1"], yticks=[], origin=(0, 0), over=0.15, zero="")
    a.function(lambda x: 1 / x, EPS, 2, color="series1")
    a.function(lambda x: 1 / x, -2, -EPS, color="series1")
    b.axes(-1.4, 2, -YMAX, YMAX, xlabel="x", ylabel="", xticks=[-1, 1], yticks=[], origin=(0, 0), over=0.15,
           zero="")
    xl = np.linspace(A, -EPS, 200)
    xr = np.linspace(EPS, B, 200)
    b.region([(A, 0)] + [(float(x), phi(x) / x) for x in xl] + [(-EPS, 0)], color="series2")
    b.region([(EPS, 0)] + [(float(x), phi(x) / x) for x in xr] + [(B, 0)], color="series1")
    b.curve([(float(x), phi(x) / x) for x in xl], color="series2")
    b.curve([(float(x), phi(x) / x) for x in xr], color="series1")
