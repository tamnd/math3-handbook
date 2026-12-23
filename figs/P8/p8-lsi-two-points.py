"""P8, Chapter 5, fig:lsi-two-points. The logarithmic Sobolev inequality for one random sign.

For f(x) = 1 + s x the entropy of f(eps)^2 is compared with (1/2)(f(1) - f(-1))^2 = 2 s^2 for |s| <= 1.4. The program
checks the inequality on the grid, the values 2 log 2 and 2 at s = 1, and the agreement to second order at s = 0.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure


def xlx(x):
    return x * math.log(x) if x > 0 else 0.0


def ent(s):
    p, q = (1 + s) ** 2, (1 - s) ** 2
    return (xlx(p) + xlx(q)) / 2 - xlx((p + q) / 2)


S = np.linspace(-1.4, 1.4, 281)
assert all(ent(s) <= 2 * s * s + 1e-12 for s in S)
assert math.isclose(ent(1), 2 * math.log(2)) and math.isclose(ent(1), 1.386, abs_tol=5e-4)
assert math.isclose(ent(0.01) / (2 * 0.01**2), 1, abs_tol=1e-3)

ALT = ("Two curves over s from -1.4 to 1.4, both 0 at s = 0. The dashed parabola 2s^2 is above the solid entropy curve. "
       "Dots at s = 1 mark the heights 1.39 and 2.")


@figure("p8-lsi-two-points", size=(WIDE * 0.9, 2.1), aspect="auto", alt=ALT)
def two(a):
    a.axes(-1.5, 1.5, 0, 4.1, xlabel="s", ylabel="", xticks=[-1, 1], yticks=[1, 2, 3, 4], origin=(0, 0), over=0.03)
    a.curve([(s, 2 * s * s) for s in S], color="ink", width=0.9, dash="dashed")
    a.curve([(s, ent(s)) for s in S], color="accent", width=1.2)
    a.point((1, 2), color="ink", r=1.6)
    a.point((1, ent(1)), color="accent", r=1.6)
