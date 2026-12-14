"""F1, Chapter 5, fig:fun-inverse-mirror. The graph of an inverse function is the mirror image in the line y = x.

The function f(x) = x^2 on [0, 2] has the inverse f^{-1}(y) = sqrt(y) on [0, 4]. The point (1.5, 2.25) of the graph of
f and the point (2.25, 1.5) of the graph of the inverse are mirror images. The method: the program checks that
sqrt(f(x)) = x on a grid of [0, 2] and that the two marked points are reflections of each other in y = x.
"""

import numpy as np

from mhb.figlib import figure, style

xs = np.linspace(0, 2, 401)
assert np.allclose(np.sqrt(xs ** 2), xs)
P = (1.5, 2.25)
Q = (P[1], P[0])
mid = ((P[0] + Q[0]) / 2, (P[1] + Q[1]) / 2)
assert abs(mid[0] - mid[1]) < 1e-12

ALT = ("Axes from 0 to 4. The curve y = x^2 from (0, 0) to (2, 4) in colour, the curve y = square root of x from "
       "(0, 0) to (4, 2) in black, and the dashed line y = x between them. A dotted segment joins the point "
       "(1.5, 2.25) on the first curve to its mirror point (2.25, 1.5) on the second; it crosses y = x at a right "
       "angle.")


@figure("f1-inverse-mirror", size=(2.7, 2.6), alt=ALT)
def mirror(c):
    c.axes(0, 4.2, 0, 4.2, xticks=[1, 2, 3, 4], yticks=[1, 2, 3, 4])
    c.segment((0, 0), (4.3, 4.3), color="muted", dash="dashed")
    c.function(lambda x: x * x, 0, 2.05, color="accent", width=style.CURVE)
    c.function(np.sqrt, 0, 4.2, color="ink", width=style.CURVE, n=400)
    c.segment(P, Q, color="muted", dash="dotted")
    c.point(P, color="accent", r=2.0)
    c.point(Q, color="ink", r=2.0)
    c.label((1.95, 3.9), "y = x^2", pos="left", color="accent", size="footnotesize")
    c.label((3.6, 1.9), r"y = \sqrt{x}", pos="below", size="footnotesize")
    c.label((4.25, 4.25), "y = x", pos="above", color="muted", size="footnotesize")
