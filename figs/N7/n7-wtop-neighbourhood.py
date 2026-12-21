"""N7, Chapter 7, fig:wtop-neighbourhood. A basic weak neighbourhood of 0 in R^3 given by two functionals.

With f_1(x) = x_1, f_2(x) = x_2 and eps = 0.5, the set U = {|f_1(x)| < eps, |f_2(x)| < eps} is the prism of square
cross section around the x_3 axis, the kernel of x -> (f_1(x), f_2(x)). The figure draws a piece of the prism of height
3.2 and the line f_1 = f_2 = 0. The program checks that the line lies in U, that U is not bounded, and that the points
with |x_1| >= eps are not in U.
"""

import numpy as np

from mhb.figlib import figure

EPS = 0.5
F = np.array([[1.0, 0.0, 0.0], [0.0, 1.0, 0.0]])
Z = 1.6


def in_u(x):
    return bool(np.all(np.abs(F @ x) < EPS))


for t in np.linspace(-100, 100, 41):
    assert in_u(np.array([0.0, 0.0, t]))
assert np.linalg.matrix_rank(F) == 2
assert np.allclose(F @ np.array([0.0, 0.0, 1.0]), 0)
assert not in_u(np.array([EPS, 0.0, 0.0])) and not in_u(np.array([0.0, -EPS, 3.0]))
SQ = [(-EPS, -EPS), (EPS, -EPS), (EPS, EPS), (-EPS, EPS)]

ALT = ("A piece of an infinite square prism in space, centred on the vertical axis, cut off at the top and the "
       "bottom. The vertical axis is drawn as a dashed line through the prism: it is the line where both "
       "functionals vanish. Two short arrows show the other coordinate axes. The prism is the set where both "
       "functionals are smaller than epsilon in absolute value.")


@figure("n7-wtop-neighbourhood", size=(2.9, 2.6), view=(30, 18), alt=ALT)
def neighbourhood(c):
    for i in range(4):
        (a, b), (p, q) = SQ[i], SQ[(i + 1) % 4]
        c.polygon3([(a, b, -Z), (p, q, -Z), (p, q, Z), (a, b, Z)], fill="accent", k=0.8, opacity=0.45, edge="accent")
    c.segment3((0, 0, -Z - 0.5), (0, 0, Z + 0.5), color="ink", width=0.8, dash="dashed")
    c.arrow3((0, 0, 0), (1.4, 0, 0), color="muted", width=0.5, label="x_1")
    c.arrow3((0, 0, 0), (0, 1.4, 0), color="muted", width=0.5, label="x_2")
    c.label((0, 0, Z + 0.5), "f_1 = f_2 = 0", pos="above", size="scriptsize")
    c.label((-EPS, EPS, -0.6 * Z), r"|f_1|, |f_2| < \varepsilon", pos="right", size="scriptsize", color="accent")
