"""A1, Chapter 14, fig:iris-pca. The iris flowers in the plane of the first two principal directions.

Each flower i is the point (z_{i1}, z_{i2}) of its first two scores, from the covariance matrix of the raw data in cm,
with the signs of the Go package (the largest entry of each direction is positive). setosa: filled circles,
versicolor: hollow circles, virginica: crosses. The method: c14kit.pca computes the scores; the program checks the
ranges of the first score of each species, -3.22..-2.20, -0.91..1.56 and 0.52..3.80, and that the first score on its
own separates setosa from the others.
"""

import numpy as np
from c14kit import SPECIES, cross, iris, pca

from mhb.figlib import figure

X, NAMES = iris()
_, _, LAM, W, Z = pca(X)
assert np.allclose(W[:, 0], [0.3614, -0.0845, 0.8567, 0.3583], atol=1e-4)
RANGE = {s: (Z[[n == s for n in NAMES], 0].min(), Z[[n == s for n in NAMES], 0].max()) for s in SPECIES}
assert np.allclose(RANGE["setosa"], (-3.224, -2.200), atol=1e-3)
assert np.allclose(RANGE["versicolor"], (-0.906, 1.558), atol=1e-3)
assert np.allclose(RANGE["virginica"], (0.521, 3.796), atol=1e-3)
assert RANGE["setosa"][1] < min(RANGE["versicolor"][0], RANGE["virginica"][0]) - 1
ALT = ("A scatter plot of 150 points with the first score from -3.2 to 3.8 across and the second score from -1.3 "
       "to 1.4 up. The setosa flowers, filled circles, form a separate group on the left. The versicolor flowers, "
       "hollow circles, and the virginica flowers, crosses, form two groups on the right that overlap a little.")


@figure("a1-iris-pca", size=(4.5, 2.2), alt=ALT)
def iris_pca(c):
    c.view(-3.9, 4.6, -1.9, 2.0)
    c.axes(-3.6, 4.2, -1.5, 1.7, xlabel=r"z_1", ylabel=r"z_2", xticks=[-3, -2, -1, 1, 2, 3, 4], yticks=[-1, 1],
           over=0.25, xticklabels=["", "-2", "-1", "", "", "3", "4"], zero="")
    # the clouds cover the axis at -3, 0, 1 and 2, so those ticks carry no number
    for z, n in zip(Z, NAMES):
        p = (z[0], z[1])
        if n == "setosa":
            c.point(p, color="series1", r=1.2)
        elif n == "versicolor":
            c.point(p, color="series2", hollow=True, r=1.5)
        else:
            cross(c, p, 0.055, "series3")
    c.text((-2.7, 1.75), "setosa", color="series1", size="footnotesize")
    c.text((0.3, -1.75), "versicolor", color="series2", size="footnotesize")
    c.text((3.0, 1.75), "virginica", color="series3", size="footnotesize")
