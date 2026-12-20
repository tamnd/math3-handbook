"""C5, Chapter 1, fig:dmx-parallel. The parallel coordinate plot of the 150 iris flowers. Each vertical axis is one
measurement scaled from its least to its largest value, and each flower is a broken line through its four values:
setosa solid, versicolor dashed, virginica dotted, in the three series colours. The program checks the ranges of the
four measurements, 4.3 to 7.9, 2.0 to 4.4, 1.0 to 6.9 and 0.1 to 2.5 cm, and that the petal length of setosa (1.0 to
1.9 cm) does not meet that of the other two species (3.0 to 6.9 cm)."""

import numpy as np

from _dmx import IRIS_SPECIES, iris
from mhb.figlib import WIDE, figure

X, SP = iris()
LO, HI = X.min(0), X.max(0)
assert np.allclose(LO, [4.3, 2.0, 1.0, 0.1]) and np.allclose(HI, [7.9, 4.4, 6.9, 2.5])
SET = X[[s == "setosa" for s in SP]]
REST = X[[s != "setosa" for s in SP]]
assert SET[:, 2].max() == 1.9 and REST[:, 2].min() == 3.0
NAMES = ["sepal length", "sepal width", "petal length", "petal width"]
DASH = ["solid", "dashed", "dotted"]
GAP = 1.4

ALT = ("Four vertical axes for sepal length, sepal width, petal length and petal width, each from its least to its "
       "largest value. 150 broken lines cross them. The setosa lines, solid, run low on the two petal axes and high "
       "on sepal width. The versicolor and virginica lines, dashed and dotted, run high on the petal axes and overlap "
       "each other.")


@figure("c5-dmx-parallel", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def parallel(c):
    U = (X - LO) / (HI - LO)
    for x, s in zip(U, SP):
        k = IRIS_SPECIES.index(s)
        c.path([(GAP * j, x[j]) for j in range(4)], color=f"series{k + 1}", width=0.35, dash=DASH[k])
    for j in range(4):
        c.segment((GAP * j, 0), (GAP * j, 1), color="ink", width=0.6, layer=0)
        c.text((GAP * j, -0.1), NAMES[j], pos="below", size="footnotesize")
        c.text((GAP * j, 1.04), f"{HI[j]:g}", pos="above", size="scriptsize", color="muted")
        c.text((GAP * j, -0.01), f"{LO[j]:g}", pos="below", size="scriptsize", color="muted")
    for k, s in enumerate(IRIS_SPECIES):
        c.text((GAP * 3 + 0.25, 0.85 - 0.22 * k), s, pos="right", size="footnotesize", color=f"series{k + 1}")
