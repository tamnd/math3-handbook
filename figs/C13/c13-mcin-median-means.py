"""C13, Chapter 1, fig:mcin-median-means. One sample of n = 1000 values of the Student law t_3, drawn as
Z/sqrt((G_1^2 + G_2^2 + G_3^2)/3) from numpy's generator with the seed 55, cut into k = 40 groups of m = 25. Each
dot is a group mean at the height of its group number; the vertical line is the lower median (the 20th smallest
mean), the grey dashed line, drawn on top, is 0, and the band is +-2 sigma/sqrt(m) = +-2 sqrt(3)/5. Checked: the radius is 0.6928; all
40 means lie in [-1.9, 1.9]; the median lies inside the band."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure, style  # noqa: E402

import math  # noqa: E402

import numpy as np  # noqa: E402

K, M = 40, 25
RNG = np.random.default_rng(55)
Z = RNG.standard_normal(K * M)
C = (RNG.standard_normal((K * M, 3)) ** 2).sum(axis=1)
T = Z / np.sqrt(C / 3)
MEANS = T.reshape(K, M).mean(axis=1)
MED = float(np.sort(MEANS)[(K + 1) // 2 - 1])
R = 2 * math.sqrt(3) / math.sqrt(M)
assert abs(R - 0.6928) < 5e-5
assert np.abs(MEANS).max() <= 1.9
assert abs(MED) < R

ALT = (f"Forty dots, one per row from 1 to 40, at the group means of a Student t sample. A shaded band from minus "
       f"0.69 to 0.69 holds {int((np.abs(MEANS) <= R).sum())} of the dots. A solid vertical line marks the median "
       f"at {MED:.2f}, close to a grey dashed line, drawn on top, at the true mean 0.")


@figure("c13-mcin-median-means", size=(FULL, 3.2), aspect="auto", alt=ALT)
def draw(c):
    c.region([(-R, 0.3), (R, 0.3), (R, K + 0.7), (-R, K + 0.7)], color="accent", k=0.85)
    c.axes(-2, 2, 0, K + 1, xlabel=r"\text{group mean}", ylabel=r"\text{group}", xticks=[-2, -1, 0, 1, 2],
           yticks=[1, 10, 20, 30, 40], origin=(-2, 0), over=0.1)
    c.segment((MED, 0), (MED, K + 1), color="ink", width=style.VECTOR)
    c.segment((0, 0), (0, K + 1), color="muted", width=style.VECTOR, dash="dashed")
    for j, v in enumerate(MEANS):
        c.point((float(v), j + 1), color="accent", r=1.5)
    c.label((max(MED, 0), K + 1), r"\text{median}", pos="above right", size="footnotesize")
    c.label((min(MED, 0), K + 1), r"\text{true mean}", pos="above left", color="muted", size="footnotesize")
