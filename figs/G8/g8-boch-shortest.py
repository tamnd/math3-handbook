"""G8, Chapter 12, fig:boch-shortest.

The class of dx on the torus R^2/Z^2 with the flat metric. The form eta = d((sqrt 2/(2 pi)) sin 2 pi x) = sqrt 2 cos(2 pi x) dx is
exact, orthogonal to dx in L^2 and has the norm 1. So the forms dx + t eta have the square 1 + t^2 of the norm.

(a) The plane with the orthonormal basis dx, eta. The class is the line at the distance 1 from 0. (b) The length |dx + t eta| =
|1 + t sqrt 2 cos 2 pi x| for t = 0 and t = 0.6. The program checks the integrals, the least value 0.151 and the norm 1.166.
"""

import math

import numpy as np

from g8rcurkit import Plot
from mhb.figlib import FULL, figure

T, N = 0.6, 4000
x = (np.arange(N) + 0.5) / N
eta = math.sqrt(2) * np.cos(2 * np.pi * x)
assert abs(eta.mean()) < 1e-12 and abs((eta * eta).mean() - 1) < 1e-12
length = np.abs(1 + T * eta)
assert abs(length.min() - 0.151) < 5e-4 and abs(math.sqrt((length ** 2).mean()) - 1.166) < 5e-4
ALT = ("Two panels. On the left a line parallel to an axis, with the vector from 0 to its nearest point and a longer vector to another "
       "point of the line. On the right the constant 1 and a wave that goes above and below it.")


@figure("g8-boch-shortest", size=(FULL, 2.3), panels=2, ratios=(1.0, 1.2), share=False, alt=ALT)
def picture(a, b):
    a.path([(-0.45, 0), (1.35, 0)], color="muted", width=0.5)
    a.path([(0, -0.3), (0, 1.2)], color="muted", width=0.5)
    a.path([(-0.45, 1), (1.35, 1)], color="series3", width=1.3)
    a.arrow((0, 0), (0, 1), color="series1", width=1.4)
    a.arrow((0, 0), (T, 1), color="series2", width=1.4)
    a.right_angle((0, 1), (0, 0), (1, 1))
    a.label((0, 0.5), "dx", pos="left", size="footnotesize", color="series1")
    a.label((0.33, 0.52), r"\omega_t", pos="right", size="footnotesize", color="series2")
    a.label((0.3, 1), r"t\eta", pos="above", size="footnotesize")
    a.label((1.35, 1), r"dx + d\alpha", pos="above left", size="footnotesize", color="series3")
    a.label((1.35, 0), r"\eta", pos="above left", size="footnotesize")
    a.point((0, 0), "0", pos="below left", size="footnotesize")
    p = Plot(b, (0, 1), (0, 2), xlabel="x", ylabel=r"|\omega_t|", xticks=[(0.5, r"\frac{1}{2}"), (1, "1")], yticks=[(1, "1"), (2, "2")],
             W=3.0, H=2.0)
    p.path([(0, 1), (1, 1)], color="series1", width=1.4)
    p.f(lambda s: abs(1 + T * math.sqrt(2) * math.cos(2 * math.pi * s)), 0, 1, n=120, color="series2", width=1.4, dash="dashed")
    p.label((0.5, 1), "t = 0", pos="above", color="series1")
    p.label((0.82, 1.42), "t = 0.6", pos="left", color="series2")
