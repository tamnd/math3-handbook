"""N12, Chapter 3, fig:spbd-cantor. The Fourier coefficients of the Cantor measure do not tend to 0.

|mu_c^(n)| = prod_{k >= 1} |cos(2 pi n / 3^k)| for 1 <= n <= 250, the product cut when the factors are 1 to double
precision. The program checks the product against the mean of exp(2 pi i n x) over the 2^14 left endpoints of the
14th stage of the Cantor set, an exact formula for the measure that gives each of these intervals mass 2^-14 up to
an error of order n 3^-14. It checks that n = 3^m for m = 0, ..., 5 all give 0.3714 to four places, and that no
coefficient exceeds it.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure


def coef(n):
    p, t = 1.0, float(n)
    for _ in range(80):
        t /= 3
        p *= abs(math.cos(2 * math.pi * t))
    return p


NS = np.arange(1, 251)
C = np.array([coef(int(n)) for n in NS])
POW = [3 ** m for m in range(6)]
for n in POW:
    assert abs(coef(n) - coef(1)) < 1e-13
assert abs(coef(1) - 0.3714) < 5e-5
assert C.max() <= coef(1) + 1e-12
LEFT = np.zeros(1)
for k in range(1, 15):
    LEFT = np.concatenate([LEFT, LEFT + 2 / 3 ** k])
for n in (1, 2, 5, 9, 40):
    m = abs(np.mean(np.exp(2j * math.pi * n * LEFT)))
    assert abs(m - coef(n)) < 3e-5 * n, n

ALT = ("A scatter of 250 small dots for n from 1 to 250, with heights between 0 and 0.37, many near 0 and a few "
       "high. Six larger dots at n = 1, 3, 9, 27, 81, 243 all sit on a dashed horizontal line at height 0.3714.")


@figure("n12-spbd-cantor", size=(WIDE * 1.1, 1.9), aspect="auto", alt=ALT)
def cantor(c):
    c.axes(0, 262, 0, 0.42, xlabel="n", ylabel=r"|\hat\mu_c(n)|", xticks=[50, 100, 150, 200, 250],
           yticks=[0.1, 0.2, 0.3], over=0.03)
    c.path([(0, coef(1)), (255, coef(1))], color="muted", width=0.5, dash="dashed")
    c.label((255, coef(1)), "0.3714", pos="above left", size="scriptsize", color="muted")
    for n, v in zip(NS, C):
        if int(n) not in POW:
            c.point((float(n), float(v)), color="ink", r=0.8)
    for n in POW:
        c.point((float(n), coef(n)), color="accent", r=2.0)
