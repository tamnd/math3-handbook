"""C5, Chapter 4, fig:rgl-soft. For an orthogonal design with X^T X = n I each method acts on the least squares
coefficient z of one column by itself. The lasso with the weight lam = 1 gives the soft thresholding S(z, 1), best
subset selection gives the hard thresholding z 1{|z| > 1}, and ridge regression with the weight lam = n gives z / 2.
The light line is z itself."""

import numpy as np

from _rgl import soft
from mhb.figlib import FULL, figure

Z = np.linspace(-3, 3, 601)
assert [float(soft(z, 1)) for z in (3, -0.5, 1)] == [2.0, 0.0, 0.0]
assert np.all(np.abs(soft(Z, 1) - Z) <= 1 + 1e-12)

ALT = ("Three functions of the least squares coefficient z from -3 to 3, with the line of slope 1 in light grey. "
       "Soft thresholding is 0 between -1 and 1 and parallel to the light line, one unit below it, outside. Hard "
       "thresholding is 0 between -1 and 1 and jumps to the light line at -1 and 1. Ridge is the line z/2, which is "
       "never 0 except at z = 0.")


@figure("c5-rgl-soft", size=(FULL, 2.6), aspect="equal", alt=ALT)
def soft_fig(c):
    c.axes(-3, 3, -3, 3, xlabel="z", ylabel="", xticks=[-3, -2, -1, 1, 2], yticks=[-3, -2, -1, 1, 2, 3],
           zero="", over=0.25)
    c.path([(-3, -3), (3, 3)], color="light", width=0.6)
    c.path([(z, float(soft(z, 1))) for z in (-3, -1, 1, 3)], color="series1", width=1.1)
    c.path([(-3, -3), (-1, -1)], color="series2", width=1.0, dash="dashed")
    c.path([(-1, 0), (1, 0)], color="series2", width=1.0, dash="dashed")
    c.path([(1, 1), (3, 3)], color="series2", width=1.0, dash="dashed")
    c.point((-1, -1), color="series2", r=1.3)
    c.point((1, 1), color="series2", r=1.3)
    c.point((-1, 0), color="series2", r=1.3, hollow=True)
    c.point((1, 0), color="series2", r=1.3, hollow=True)
    c.path([(-3, -1.5), (3, 1.5)], color="series3", width=1.0, dash="dotted")
    c.text((2.95, 2.0), "soft", pos="below right", size="footnotesize", color="series1")
    c.text((2.3, 2.75), "hard", pos="left", size="footnotesize", color="series2")
    c.text((-2.4, -1.2), "ridge", pos="above left", size="footnotesize", color="series3")
