"""N5, Chapter 4, fig:cif-mean-value.

The mean value property for f(z) = e^z on the unit circle. Panel (a): twelve equally spaced points on the circle
|z| = 1. Panel (b): the image of the circle under e^z, the twelve image points, and their mean, which is f(0) = 1 up to
the term 1/12! of the trapezoid error.

The method: the program computes the twelve values and checks that their mean is within 1e-8 of 1.
"""

import cmath
import math

from mhb.figlib import FULL, figure

N = 12
ZS = [cmath.exp(2j * math.pi * k / N) for k in range(N)]
WS = [cmath.exp(z) for z in ZS]
MEAN = sum(WS) / N
assert abs(MEAN - 1) < 1e-8
CURVE = [cmath.exp(cmath.exp(2j * math.pi * k / 300)) for k in range(301)]
assert max(abs(w) for w in CURVE) < math.e + 1e-9
ALT = ("Two panels. On the left, the unit circle with twelve equally spaced points and its centre. On the right, a "
       "closed curve, the image of the circle under the exponential, running from about 0.37 to 2.72 along the real "
       "axis, with the twelve image points on it and their mean marked at the point 1.")


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("n5-cif-mean-value", size=(FULL, 2.1), panels=2, share=False, ratios=(1, 1.35), alt=ALT)
def mean_value(a, b):
    a.view(-1.4, 1.5, -1.35, 1.4)
    halo_axes(a, -1.25, 1.25, -1.2, 1.2, xlabel="x", ylabel="y", xticks=[1], yticks=[1])
    a.circle((0, 0), 1, color="ink", width=0.8)
    for z in ZS:
        a.point((z.real, z.imag), color="accent")
    a.point((0, 0))
    a.caption = "Twelve points on $|z| = 1$"
    b.view(-0.3, 3.1, -1.5, 1.5)
    halo_axes(b, -0.2, 2.9, -1.35, 1.35, xlabel="u", ylabel="v", xticks=[1, 2], yticks=[-1, 1])
    b.curve([(w.real, w.imag) for w in CURVE], color="ink", width=0.8)
    for w in WS:
        b.point((w.real, w.imag), color="accent")
    b.point((MEAN.real, MEAN.imag), color="ink", r=2.2)
    b.label((MEAN.real, MEAN.imag), "\\text{mean} = 1", pos="below right", size="scriptsize")
    b.caption = "Their images under $e^z$"
