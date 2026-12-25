"""N13, Chapter 6, fig:hml-variation. A symbol with a jump in each octave.

m(xi) = 2 - xi/2^j for 2^j <= xi < 2^{j+1}. In each octave it falls from 1 to 0 and then jumps to 1. So the variation
over each interval [2^j, 2^{j+1}] is 2, and over [2^-k, 1] it is 2k.
"""

import math

from mhb.figlib import FULL, figure


def m(x):
    return 2 - x / 2 ** math.floor(math.log2(x))


def variation(a, b, n=4096):
    v = [m(a + (b - a) * k / n) for k in range(n + 1)]
    return sum(abs(q - p) for p, q in zip(v, v[1:]))


for j in range(-4, 3):
    assert abs(variation(2.0 ** j, 2.0 ** (j + 1)) - 2) < 1e-3
assert abs(variation(1 / 16, 1, 15 * 1024) - 8) < 1e-2

ALT = ("A graph over the positive half-line. On each interval from one power of two to the next it falls on a line from 1 "
       "to 0, and then it jumps back to 1. The intervals become shorter toward 0.")


@figure("n13-hml-variation", size=(FULL * 0.9, 1.6), aspect="auto", alt=ALT)
def variation_figure(c):
    c.axes(0, 8, 0, 1.1, xlabel=r"\xi", ylabel="", xticks=[1, 2, 4, 8], yticks=[1], over=0.2, zero="0")
    for j in range(-7, 3):
        a, b = 2.0 ** j, 2.0 ** (j + 1)
        c.segment((a, 1), (b, 0), color="accent", width=1.2 if j > -4 else 0.7)
        if j > -4:
            c.segment((b, 0), (b, 1), color="muted", width=0.5, dash="dashed")
