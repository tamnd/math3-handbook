"""N2, Chapter 12, fig:li-fence.

The line integral of a function with respect to arc length as the area of a fence. The curve is the quarter circle
gamma(t) = (2 cos t, 2 sin t), 0 <= t <= pi/2, in the (x, y)-plane, and the height is f(x, y) = 1 + xy/4. The fence
stands on the curve and reaches up to the graph of f.

The method: the program checks that the area int f ds = int_0^(pi/2) f(gamma(t)) |gamma'(t)| dt equals pi + 1, the
value of Example ex:li-fence, by Simpson's rule, and that the sum of the areas of thin trapezoids of the drawn fence
is close to it.
"""

import math

import numpy as np

from mhb.figlib import figure


def f(x, y):
    return 1 + x * y / 4


T = np.linspace(0, math.pi / 2, 61)
BASE = [(2 * math.cos(t), 2 * math.sin(t), 0.0) for t in T]
TOP = [(x, y, f(x, y)) for x, y, _ in BASE]
N = 600
H = (math.pi / 2) / N
SIMP = H / 3 * sum((1 if k in (0, N) else 4 if k % 2 else 2) * f(2 * math.cos(k * H), 2 * math.sin(k * H)) * 2
                   for k in range(N + 1))
assert abs(SIMP - (math.pi + 1)) < 1e-10
TRAP = sum(math.dist(BASE[i][:2], BASE[i + 1][:2]) * (TOP[i][2] + TOP[i + 1][2]) / 2 for i in range(len(T) - 1))
assert abs(TRAP - (math.pi + 1)) < 1e-2
ALT = ("Three axes x, y, z. In the floor a quarter circle of radius 2 goes from the x-axis to the y-axis. A curved "
       "fence stands on it; its top edge is at height 1 at both ends and rises to 1.5 in the middle. The fence is "
       "shaded and a thin vertical strip of it is marked with its width delta s and its height f.")


@figure("n2-line-integral-fence", size=(3.4, 2.6), view=(35, 22), alt=ALT)
def fence(c):
    c.axes3((2.6, 2.6, 2.0))
    c.polygon3(BASE + TOP[::-1], k=0.75, edge="muted")
    i = 34
    c.polygon3([BASE[i], BASE[i + 3], TOP[i + 3], TOP[i]], k=0.45, edge="ink")
    c.path(BASE, color="accent", width=1.2)
    c.path(TOP, color="ink", width=0.8)
    for p in (BASE[0], BASE[-1]):
        c.segment3(p, (p[0], p[1], f(p[0], p[1])), color="muted", width=0.4)
    c.label(BASE[12], r"\boldsymbol{\gamma}", pos="below", color="accent")
    c.label(TOP[i + 1], r"f", pos="above")
    c.label(BASE[i + 1], r"\Delta s", pos="below", size="small")
