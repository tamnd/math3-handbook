"""N24, Chapter 6, fig:plem-line. The real and the imaginary part of 1/(x - i eps) for three values of eps.

The program checks the area pi under the imaginary part with the arctangent and with a sum.
"""

import math

from mhb.figlib import FULL, figure

EPS = (0.4, 0.2, 0.1)


def re(x, e):
    return x / (x * x + e * e)


def im(x, e):
    return e / (x * x + e * e)


for _e in EPS:
    _w = 1 / complex(0.3, -_e)
    assert abs(_w - complex(re(0.3, _e), im(0.3, _e))) < 1e-12
    _sum = sum(im(-50 + (i + 0.5) * 0.01, _e) for i in range(10000)) * 0.01
    assert abs(_sum + 2 * math.atan(_e / 50) - math.pi) < 1e-6
    assert abs(max(re(i / 1000, _e) for i in range(1, 2000)) - 1 / (2 * _e)) < 1e-9

ALT = ("Two panels over x from minus 2 to 2, each with three curves. Left, odd curves that pass through 0, with a lowest and "
       "a highest point that move to 0 and grow as epsilon decreases. Away from 0 the curves agree. Right, peaks at 0 with "
       "the heights 2.5, 5 and 10, which become narrower.")


@figure("n24-plem-line", size=(FULL * 0.95, 2.4), panels=2, share=False, aspect="auto", alt=ALT)
def line(left, right):
    left.axes(-2, 2.3, -5.4, 5.4, xlabel="x", ylabel="", xticks=[2], yticks=[-5, 5], over=0.15, zero="")
    right.axes(-2, 2.3, 0, 10.6, xlabel="x", ylabel="", xticks=[-2, 2], yticks=[10], over=0.15, zero="")
    for k, e in enumerate(EPS):
        color = f"series{k + 1}"
        left.function(lambda x: re(x, e), -2, 2, n=600, color=color, width=1.1)
        right.function(lambda x: im(x, e), -2, 2, n=600, color=color, width=1.1)
        for c, y in ((left, 3.4 + 0.8 * k), (right, 6.8 + 0.8 * k)):
            c.label((1.2, y), rf"\varepsilon = {e}", pos="center", size="footnotesize", color=color)
