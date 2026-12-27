"""N24, Chapter 4, fig:abeq-orders. The integrals of order beta of the constant 1: t^beta / Gamma(beta + 1).

The four curves are for beta = 1/4, 1/2, 3/4 and 1, for t from 0 to 2. The program checks the value for beta = 1/2 with
a sum over the kernel (t - s)^(-1/2) / Gamma(1/2).
"""

import math

from mhb.figlib import FULL, figure

BETAS = (0.25, 0.5, 0.75, 1.0)
NAMES = (r"\frac14", r"\frac12", r"\frac34", "1")
DASH = ("solid", "dashed", "dotted", "solid")


def value(b, t):
    return t ** b / math.gamma(b + 1)


_n = 2000
_s = sum(2 * (math.sqrt((i + 1) / _n) - math.sqrt(i / _n)) for i in range(_n)) / math.gamma(0.5)
assert abs(_s - value(0.5, 1)) < 1e-9
assert [value(b, 2) for b in BETAS] == sorted(value(b, 2) for b in BETAS)
assert [value(b, 0.3) for b in BETAS] == sorted((value(b, 0.3) for b in BETAS), reverse=True)

ALT = ("Four curves from the origin for t from 0 to 2. The curve for the order 1 is a straight line. The others start "
       "with a vertical tangent and bend to the right, and the smaller the order, the faster they rise at the start. "
       "Near t = 1 they cross, and at t = 2 the order 1 is the highest and the order one quarter the lowest.")


@figure("n24-abeq-orders", size=(FULL * 0.72, 2.6), aspect="auto", alt=ALT)
def orders(c):
    c.axes(0, 2.0, 0, 2.1, xlabel="t", ylabel="", xticks=[1, 2], yticks=[1, 2], over=0.05)
    for k, b in enumerate(BETAS):
        pts = [(2 * (i / 160) ** 3, value(b, 2 * (i / 160) ** 3)) for i in range(161)]
        c.curve(pts, color=f"series{k + 1}", width=1.3, dash=DASH[k])
        name = rf"\beta = {NAMES[k]}"
        c.label((2, value(b, 2)), name, pos="right", size="scriptsize", color=f"series{k + 1}", gap=5)
