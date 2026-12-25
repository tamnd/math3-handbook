"""G8, Chapter 4, fig:rcur-warped.

The metric dr^2 + f(r)^2 ds^2 with f = tanh r on R^3. (a) f with the profiles r and sin r. (b) The curvatures -f''/f of the planes
with d_r and (1 - f'^2)/f^2 of the planes tangent to the spheres. With s = 1/cosh r they are 2 s^2 and 1 + s^2.

The program checks the two formulas by differences of f, the value 2 of both at r = 0 and the limits 0 and 1.
"""

import math

import numpy as np

from g8rcurkit import Plot
from mhb.figlib import FULL, figure


def k1(r):
    return 2 / math.cosh(r) ** 2


def k2(r):
    return 1 + 1 / math.cosh(r) ** 2


f = math.tanh
for r in np.linspace(0.2, 4, 20):
    h = 1e-4
    d, dd = (f(r + h) - f(r - h)) / (2 * h), (f(r + h) - 2 * f(r) + f(r - h)) / h ** 2
    assert abs(-dd / f(r) - k1(r)) < 1e-5 and abs((1 - d * d) / f(r) ** 2 - k2(r)) < 1e-5
assert k1(0) == k2(0) == 2 and k1(12) < 1e-9 and abs(k2(12) - 1) < 1e-9
ALT = ("Two panels. On the left the curve tanh r starts like the line r, stays below 1 and becomes flat. The dashed line r and the "
       "dashed arch sin r are beside it. On the right two falling curves start at 2. One goes to 0, the other to 1.")


@figure("g8-rcur-warped", size=(FULL, 2.4), panels=2, ratios=(1.0, 1.0), share=False, alt=ALT)
def warped(a, b):
    p = Plot(a, (0, 3.3), (0, 1.6), xlabel="r", xticks=[(1, "1"), (2, "2"), (3, "3")], yticks=[(1, "1")])
    p.f(lambda r: r, 0, 1.5, color="muted", width=0.9, dash="dashed")
    p.f(math.sin, 0, math.pi, color="muted", width=0.9, dash="dashed")
    p.f(f, 0, 3.2, color="accent", width=1.3)
    p.label((1.5, 1.5), "r")
    p.label((2.6, math.sin(2.6)), r"\sin r", pos="below left")
    p.label((2.5, f(2.5)), r"\tanh r", pos="above")
    q = Plot(b, (0, 3.3), (0, 2.1), xlabel="r", xticks=[(1, "1"), (2, "2"), (3, "3")], yticks=[(1, "1"), (2, "2")])
    q.path([(0, 1), (3.2, 1)], color="muted", width=0.6, dash="dashed")
    q.f(k1, 0, 3.2, color="accent", width=1.3)
    q.f(k2, 0, 3.2, color="ink", width=1.3)
    q.label((1.05, k1(1.05)), r"-\frac{f''}{f}", pos="below left", gap=2)
    q.label((1.05, k2(1.05)), r"\frac{1 - f'^2}{f^2}", pos="above right", gap=3)
