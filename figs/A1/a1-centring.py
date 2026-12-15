"""A1, Chapter 14, fig:centring. Centring moves the cloud and keeps its shape.

(a) The iris flowers with the petal length across and the sepal length up, in cm, and the mean (3.758, 5.843) as a
hollow dot. (b) The rows of X_c for the same two features: the mean is at the origin. Both panels use one scale. The
method: the program checks that the columns of the centred data add up to 0.
"""

import numpy as np
from c14kit import iris

from mhb.figlib import FULL, figure

X, _ = iris()
P = X[:, [2, 0]]
M = P.mean(axis=0)
PC = P - M
assert np.allclose(M, [3.758, 5.84333], atol=1e-5) and np.allclose(PC.sum(axis=0), 0)
ALT = ("Two panels with the same cloud of 150 points. In the left panel the axes start at 0 and the cloud sits "
       "far from the origin, with its mean marked by a hollow dot near (3.8, 5.8). In the right panel the cloud is "
       "the same shape, but its mean is at the origin.")


@figure("a1-centring", size=(FULL, 2.5), panels=2, alt=ALT)
def centring(a, b):
    a.view(-0.6, 8.0, -0.6, 8.6)
    a.axes(0, 7.4, 0, 8.2, xlabel=r"x_3", ylabel=r"x_1", xticks=[2, 4, 6], yticks=[2, 4, 6, 8], over=0.3)
    for p in P:
        a.point(p, color="ink", r=0.8)
    a.point(M, color="accent", hollow=True, r=2.4, label=r"\mathbf{m}", pos="above left")
    a.caption = "the data"
    b.view(-4.2, 4.4, -4.3, 4.9)
    b.axes(-3.8, 3.8, -3.9, 4.5, xlabel=r"x_3 - m_3", ylabel=r"x_1 - m_1", xticks=[-2, 2], yticks=[-2, 2],
           xticklabels=["", ""], over=0.3, zero="")
    for p in PC:
        b.point(p, color="ink", r=0.8)
    b.point((0, 0), color="accent", hollow=True, r=2.4)
    b.caption = "the centred data"
