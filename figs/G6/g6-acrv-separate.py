"""G6, Chapter 8, fig:acrv-separate. The two conditions for an embedding, for a curve in the plane.

The curve is y = x^3/3 - x/2 for -1.9 <= x <= 1.9. (a) The dashed line through phi(q) misses phi(p). (b) The dashed
line crosses the curve at phi(p), and the dotted line is the tangent there. The program checks that the line of (a)
contains one point and not the other, and that the slopes at phi(p) in (b) are different.
"""

import numpy as np

from mhb.figlib import FULL, figure


def f(x):
    return x ** 3 / 3 - x / 2


P, Q = -1.25, 1.2
M = -1.5                                                  # the slope of the line of (a)
assert abs(f(Q) + M * (P - Q) - f(P)) > 1
S, N = -0.9, -1.2                                         # (b): the point and the slope of the line
T = S * S - 0.5
assert abs(T - N) > 0.5

ALT = ("Two panels with the same wave-shaped accent curve. (a) A dashed line goes through the marked point phi(q) and "
       "passes far from the marked point phi(p). (b) A dashed line crosses the curve at the marked point phi(p), and "
       "a dotted line touches it there.")


@figure("g6-acrv-separate", size=(FULL * 0.95, 1.9), panels=2, share=True, alt=ALT)
def plot(a, b):
    xs = np.linspace(-1.9, 1.9, 201)
    for c in (a, b):
        c.path([(x, f(x)) for x in xs], color="accent", width=1.4)
    a.segment((Q - 0.8, f(Q) - 0.8 * M), (Q + 0.6, f(Q) + 0.6 * M), color="ink", width=0.9, dash="dashed")
    a.point((P, f(P)), r"\varphi(p)", pos="above", r=2.2, size="footnotesize", gap=5)
    a.point((Q, f(Q)), r"\varphi(q)", pos="right", r=2.2, size="footnotesize", gap=9)
    b.segment((S - 0.7, f(S) - 0.7 * N), (S + 0.9, f(S) + 0.9 * N), color="ink", width=0.9, dash="dashed")
    b.segment((S - 1.0, f(S) - 1.0 * T), (S + 1.6, f(S) + 1.6 * T), color="ink", width=0.9, dash="dotted")
    b.point((S, f(S)), r"\varphi(p)", pos=163, r=2.2, size="footnotesize", gap=8)
