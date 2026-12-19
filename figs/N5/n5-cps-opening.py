"""N5, Chapter 2, fig:cps-opening.

The images of the unit circle under the partial sums s_n(z) = sum_{k <= n} z^k/k! for n = 1, 2, 3, 5 and under
e^z. On the circle the largest distance from s_n(z) to e^z is e - s_n(1): 0.718, 0.218, 0.052 and 0.0016.

The method: the program samples the circle, checks that the largest distance is taken at z = 1 and equals
e - s_n(1) to the quoted digits.
"""

import cmath
import math

from mhb.figlib import WIDE, figure

NS = (1, 2, 3, 5)
COLS = ("series1", "series2", "series3", "series4")
TS = [2 * math.pi * i / 720 for i in range(721)]


def s(n, z):
    return sum(z ** k / math.factorial(k) for k in range(n + 1))


GAPS = [math.e - s(n, 1) for n in NS]
assert [round(g, 3) for g in GAPS[:3]] == [0.718, 0.218, 0.052] and round(GAPS[3], 4) == 0.0016
for n, g in zip(NS, GAPS):
    worst = max(abs(s(n, cmath.exp(1j * t)) - cmath.exp(cmath.exp(1j * t))) for t in TS)
    assert abs(worst - g) < 1e-12
ALT = ("Five closed curves around the point 1. The image of the unit circle under e to the z is a loop from about 0.37 "
       "to 2.72 on the real axis. The images under the partial sums of degree 1, 2, 3 and 5 approach it; the first is "
       "a circle of radius 1 about 1.")


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("n5-cps-opening", size=(WIDE, 2.2), aspect="equal", alt=ALT)
def opening(a):
    a.view(-0.6, 3.1, -1.75, 1.75)
    halo_axes(a, -0.4, 3.0, -1.6, 1.6, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=[1, 2],
           yticks=[-1, 1])
    for n, col in zip(NS, COLS):
        a.curve([(s(n, cmath.exp(1j * t)).real, s(n, cmath.exp(1j * t)).imag) for t in TS], color=col, width=0.7)
    a.curve([(cmath.exp(cmath.exp(1j * t)).real, cmath.exp(cmath.exp(1j * t)).imag) for t in TS], color="ink",
            width=0.9)
    a.point((math.e, 0), label="e", pos="below right")
    a.label((1, -1), "s_1", pos="above", size="scriptsize", color=COLS[0])
    top = cmath.exp(cmath.exp(1j * math.pi / 4))
    a.label((top.real, top.imag), "e^z", pos="above right", size="scriptsize")
