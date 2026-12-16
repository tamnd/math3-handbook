"""N5, Chapter 11, fig:ent-order.

The values log log M(r) against log r for e^z, sin z and cos sqrt(z), for e <= r <= e^5. The maximum moduli are e^r,
sinh r and cosh sqrt(r). The first two have the slope 1 and the third the slope 1/2. At r = 100 the values are 4.605,
4.598 and 2.231.

The method: the program checks the three formulas for M(r) at r = 10 by sampling the circle, and the values at 100.
"""

import cmath
import math

from mhb.figlib import FULL, figure


def m_samp(f, r, k=20000):
    return max(abs(f(r * cmath.exp(2j * math.pi * j / k))) for j in range(k))


def csqrt_cos(z):
    return cmath.cos(cmath.sqrt(z))


for r in (2.0, 10.0):
    assert abs(m_samp(cmath.exp, r) / math.exp(r) - 1) < 1e-6
    assert abs(m_samp(cmath.sin, r) / math.sinh(r) - 1) < 1e-6
    assert abs(m_samp(csqrt_cos, r) / math.cosh(math.sqrt(r)) - 1) < 1e-6
FS = (lambda s: s, lambda s: math.log(math.log(math.sinh(math.exp(s)))),
      lambda s: math.log(math.log(math.cosh(math.exp(s / 2)))))
V = [round(f(math.log(100)), 3) for f in FS]
assert V == [4.605, 4.598, 2.231]
ALT = ("A graph of log log M(r) against log r from 1 to 5. Two lines of slope 1 lie almost on top of each other, "
       "one for e^z and one for sin z. A third line, for cos of the square root, rises with slope 1/2 from near 0 "
       "to about 2.5.")


@figure("n5-ent-order", size=(FULL * 0.6, 1.75), aspect="auto", alt=ALT)
def order(a):
    a.view(-0.3, 5.7, -0.5, 5.6)
    a.axes(0, 5.2, 0, 5.2, xlabel=r"\log r", ylabel="", xticks=[1, 2, 3, 4, 5], yticks=[1, 2, 3, 4, 5],
           over=0.2)
    a.function(FS[0], 1, 5, n=50, color="series1", width=1.0)
    a.function(FS[1], 1, 5, n=200, color="series2", width=1.0, dash="dashed")
    a.function(FS[2], 1, 5, n=200, color="series3", width=1.0)
    a.label((3.3, FS[0](3.3)), "e^z, \\sin z", pos="above left", size="scriptsize")
    a.label((4.2, FS[2](4.2)), r"\cos \sqrt{z}", pos="below right", size="scriptsize", color="series3")
