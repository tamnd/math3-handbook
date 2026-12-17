"""A5, Chapter 1, fig:fext-companion. Multiplication by theta = cube root of 2 on the basis 1, theta, theta^2.

Left: the three basis vectors, with arrows 1 -> theta -> theta^2 -> 2 = 2 * 1. Right: the matrix whose columns are
the images, the companion matrix of x^3 - 2. The program builds the matrix from the rule theta^3 = 2, and checks that
its characteristic polynomial is x^3 - 2 and that M^3 = 2 I.
"""

import numpy as np

from mhb.figlib import FULL, figure


def times_theta(v):
    a, b, c = v                     # a + b theta + c theta^2
    return [2 * c, a, b]            # theta^3 = 2


MAT = np.array([times_theta(e) for e in np.eye(3)]).T
assert (MAT == np.array([[0, 0, 2], [1, 0, 0], [0, 1, 0]])).all()
assert np.allclose(np.poly(MAT), [1, 0, 0, -2])
assert np.allclose(np.linalg.matrix_power(MAT, 3), 2 * np.eye(3))

ALT = ("Left: three dots in a row marked 1, theta and theta squared, with curved arrows from 1 to theta and from "
       "theta to theta squared, and a long arrow from theta squared back below the row to a dot marked 2 under the "
       "dot 1. Right: mu theta equals the three by three matrix with rows 0 0 2, 1 0 0, 0 1 0.")


@figure("a5-fext-companion", size=(FULL, 1.9), panels=2, ratios=(1.3, 1), share=False, alt=ALT)
def companion(a, b):
    xs = [0, 1.8, 3.6]
    names = ["1", r"\theta", r"\theta^2"]
    for x, nm in zip(xs, names):
        a.point((x, 0), nm, pos="above", r=2.2)
    for x0, x1 in zip(xs, xs[1:]):
        a.path([(x0 + 0.15, 0.25), ((x0 + x1) / 2, 0.75), (x1 - 0.15, 0.25)], smooth=True, color="accent",
               width=0.8, arrow="->")
    a.point((0, -1.0), "2 = 2\\cdot 1", pos="left", r=2.2, color="accent", lcolor="ink")
    a.path([(3.6, -0.15), (2.8, -0.95), (1.2, -1.15), (0.15, -1.0)], smooth=True, color="accent", width=0.8,
           arrow="->")
    a.label((1.8, -1.15), r"\cdot\theta", pos="below", color="accent", size="footnotesize")
    a.caption = r"multiplication by $\theta$"
    b.label((0, 0), r"\mu_\theta = \begin{pmatrix} 0 & 0 & 2 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{pmatrix}", pos="center",
            box=(3.2, 1.4))
    b.caption = "the companion matrix"
