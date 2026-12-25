"""C8, Chapter 7, fig:hmec-legendre. The Legendre transform of f(v) = v^4/4 at p = 1.5.

The gap p v - f(v) is largest at v* = p^(1/3), where f'(v*) = p, and its value is g(p) = (3/4) p^(4/3). The program
asserts this on a fine grid, and that the tangent at v* meets the vertical axis at -g(p).
"""

import numpy as np

from mhb.figlib import figure, style

P = 1.5
V = P ** (1 / 3)
G = 0.75 * P ** (4 / 3)


def f(v):
    return v**4 / 4


vs = np.linspace(-3, 3, 60001)
gap = P * vs - f(vs)
assert abs(vs[np.argmax(gap)] - V) < 1e-4 and abs(gap.max() - G) < 1e-8
assert abs(f(V) - P * V + G) < 1e-12 and P * V > f(V)
ALT = ("The graph of a convex function f with its lowest point at the origin, and a straight line p v through the "
       "origin above it. A vertical arrow at the point v star joins the graph to the line and has the label g of p. A "
       "dashed tangent of the graph at this point is parallel to the line and meets the vertical axis below the "
       "origin.")


@figure("c8-hmec-legendre", size=(3.8, 2.7), share=False, aspect="auto", alt=ALT)
def transform(c):
    c.axes(-1.5, 2.15, -1.6, 3.2, xlabel="v", ylabel="", xticks=(), yticks=(), zero="", over=0.12)
    c.curve([(v, f(v)) for v in np.linspace(-1.5, 1.87, 200)])
    c.segment((-0.6, -0.6 * P), (2.05, 2.05 * P), color="ink")
    c.segment((-0.25, -0.25 * P - G), (1.95, 1.95 * P - G), color="muted", dash="dashed")
    c.arrow((V, f(V)), (V, P * V), color="ink", width=style.VECTOR, both=True)
    c.label((V, (f(V) + P * V) / 2 - 0.05), "g(p)", pos="left", size="footnotesize", gap=3)
    c.segment((V, 0), (V, f(V)), color="muted", width=style.CTRL, dash="dashed")
    c.point((V, f(V)), r=1.7)
    c.point((0, -G), r=1.7)
    c.label((0, -G), "-g(p)", pos="left", size="footnotesize", gap=5)
    c.label((V, 0), "v_*", pos="below", size="footnotesize", gap=4)
    c.label((1.62, 1.62 * P), "pv", pos="above left", size="footnotesize", gap=3)
    c.label((-1.38, f(-1.38)), "f(v)", pos="right", color="accent", size="footnotesize", gap=5)
