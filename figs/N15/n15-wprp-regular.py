"""N15, Chapter 7, fig:wprp-regular. Directions at 0 for zw and for z - w^2.

The program computes the order at t = 0 of f(tv) for the four directions v in the picture.
"""

import numpy as np

from mhb.figlib import FULL, figure


def order(f, v):
    """The order of f(tv) at t = 0, for a function with a polynomial f(tv) of degree at most 4."""
    t = np.linspace(-1, 1, 9)
    c = np.polynomial.polynomial.polyfit(t, f(t * v[0], t * v[1]), 4)
    return next((k for k in range(5) if abs(c[k]) > 1e-9), None)


V, U = (0.9, 0.9), (1.05, 0.7)
assert order(lambda z, w: z * w, (0, 1)) is None and order(lambda z, w: z * w, V) == 2
assert order(lambda z, w: z - w * w, U) == 1 and order(lambda z, w: z - w * w, (0, 1)) == 2
ALT = ("Two panels with a horizontal z-axis and a vertical w-axis. On the left both axes are thick, since they are the "
       "zero set of zw, and an arrow v goes from 0 to the upper right between them. On the right a thick parabola "
       "opens to the right. The arrow v starts on it at 0 and runs inside it, with the words order 1, and the vertical "
       "arrow lies on its tangent at 0, with the words order 2.")


@figure("n15-wprp-regular", size=(FULL, 2.3), panels=2, alt=ALT)
def draw(a, b):
    for c in (a, b):
        c.axes(-1.2, 1.5, -1.2, 1.2, xlabel="z", ylabel="w", xticks=[], yticks=[], over=0.15, zero="")
    a.segment((-1.2, 0), (1.45, 0), color="accent", width=1.4)
    a.segment((0, -1.2), (0, 1.15), color="accent", width=1.4)
    a.segment((-0.95, -0.95), (0, 0), color="ink", width=0.5, dash="dashed")
    a.arrow((0, 0), V, color="ink")
    a.label(V, "v", pos="right", gap=4)
    a.label((-0.62, 0.62), "zw = 0", pos="center", color="accent")
    s = np.linspace(-1.15, 1.15, 81)
    b.curve([(w * w, w) for w in s], color="accent", width=1.4)
    b.arrow((0, 0), U, color="ink")
    b.arrow((0, 0), (0, 0.85), color="ink")
    b.text(U, "order 1", pos="right", size="footnotesize", gap=3)
    b.label((0.62, 0.40), "v", pos="below right", gap=2)
    b.text((0, 0.8), "order 2", pos="left", size="footnotesize", gap=4)
    b.label((0.6, -0.42), "z = w^2", pos="right", color="accent")
    a.caption = "both axes are in the zero set"
    b.caption = "two directions at 0"
