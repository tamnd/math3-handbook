"""C17, Chapter 4, fig:frdl-value. A value function with a jump at 0 and its biconjugate, and a value function with
a subgradient at 0.

(a) The problem with f(x) = exp(-sqrt(x_1 x_2)) on x >= 0 and the perturbation x_1 = u has v(u) = +inf for u < 0,
v(0) = 1 and v(u) = 0 for u > 0. Its biconjugate is 0 on [0, inf) and +inf on (-inf, 0), so the dual value 0 is
below the value 1. The program computes v on a grid by minimizing over x_2 and checks the three pieces. (b) The
problem of the least x^2 with 1 - x <= u has v(u) = max(1 - u, 0)^2. The line 1 - 2u touches v at 0, so -2 is a
subgradient and the dual value is v(0) = 1.
"""

import numpy as np

from mhb.figlib import FULL, figure


def f(x1, x2):
    return np.exp(-np.sqrt(x1 * x2))


X2 = np.logspace(-3, 8, 4001)
for u in (0.01, 0.5, 2.0):
    assert np.min(f(u, X2)) < 1e-3, u                 # v(u) = 0 for u > 0, approached as x2 grows
assert np.all(f(0.0, X2) == 1.0)                       # v(0) = 1


def v2(u):
    return max(1 - u, 0.0) ** 2


US = np.linspace(-1.5, 2.5, 4001)
assert all(v2(u) >= 1 - 2 * u - 1e-12 for u in US)     # the tangent line at 0 is below v
XS = np.linspace(-3, 3, 6001)
for u in (-1.0, 0.0, 0.5, 2.0):
    assert abs(min(x * x for x in XS if 1 - x <= u + 1e-12) - v2(u)) < 2e-3, u

ALT = ("Two panels. (a) A function that is infinite for negative u, has a filled dot at height 1 above u = 0, an "
       "open dot at the origin and the value 0 for positive u; a thick line on the positive half axis is its "
       "biconjugate. (b) A convex curve that falls to 0 at u = 1 and stays 0, with a straight line that touches it "
       "at the point (0, 1).")


@figure("c17-frdl-value", size=(FULL, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def value(a, b):
    a.view(-1.6, 2.6, -0.5, 1.8)
    a.axes(-1.3, 2.3, 0, 1.4, xlabel="u", ylabel="", xticks=[-1, 1, 2], yticks=[1])
    a.segment((0.0, 0.0), (2.3, 0.0), color="ink", width=1.6)
    a.segment((0.04, 0.0), (2.3, 0.0), color="accent", width=0.9)
    a.point((0.0, 1.0), r=1.6, color="accent")
    a.point((0.0, 0.0), r=1.6, color="accent", hollow=True)
    a.label((-0.75, 0.75), r"v = +\infty", pos="center", size="footnotesize")
    a.label((1.3, 0.0), r"v = v^{**} = 0", pos="above", size="footnotesize")
    a.label((0.0, 1.0), r"v(0) = 1", pos="right", size="footnotesize", color="accent")
    a.caption = r"$v$ jumps at $0$, and $v^{**}(0) = 0 < v(0)$"
    b.view(-1.6, 2.6, -0.9, 4.0)
    b.axes(-1.3, 2.3, -0.5, 3.6, xlabel="u", ylabel="", xticks=[-1, 1, 2], yticks=[1, 2, 3])
    b.function(v2, -0.9, 2.3, n=400, ymax=3.6, color="accent")
    b.function(lambda u: 1 - 2 * u, -1.1, 0.75, n=2, color="ink", width=0.7)
    b.point((0.0, 1.0), r=1.6)
    b.label((-0.85, v2(-0.85)), "v", pos="right", color="accent")
    b.label((-0.75, 2.5), r"1 - 2u", pos="left", size="footnotesize")
    b.caption = r"a line of slope $-2$ touches $v$ at $0$: no gap"
