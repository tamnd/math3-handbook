"""N12, Chapter 12, fig:scat-delta. The transmission and reflection probabilities of a point interaction.

For V = alpha delta, prop:scat-delta gives t = 2ik/(2ik - alpha) and r = alpha/(2ik - alpha), so
|t|^2 = 4k^2/(4k^2 + alpha^2) and |r|^2 = alpha^2/(4k^2 + alpha^2). The curves show both for alpha = 1 and k in
[0, 3]. The program checks |t|^2 + |r|^2 = 1 from the complex formulas and that the curves cross at k = 1/2.
"""

import numpy as np

from mhb.figlib import FULL, figure

ALPHA = 1.0
K = np.linspace(0.0, 3.0, 301)
KK = K[1:]
T = 2j * KK / (2j * KK - ALPHA)
R = ALPHA / (2j * KK - ALPHA)
assert np.abs(np.abs(T) ** 2 + np.abs(R) ** 2 - 1).max() < 1e-12
T2 = 4 * K ** 2 / (4 * K ** 2 + ALPHA ** 2)
R2 = ALPHA ** 2 / (4 * K ** 2 + ALPHA ** 2)
assert np.abs(T2[1:] - np.abs(T) ** 2).max() < 1e-12
assert abs(T2[50] - 0.5) < 1e-12 and abs(K[50] - 0.5) < 1e-12

ALT = ("Against k from 0 to 3, a solid curve |t|^2 rising from 0 towards 1 and a dashed curve |r|^2 falling from 1 "
       "towards 0, labelled at their right ends. They cross at k = 1/2 at the height 1/2, marked by a dot.")


@figure("n12-scat-delta", size=(FULL, 2.0), aspect="auto", alt=ALT)
def delta(a):
    a.axes(0, 3, 0, 1.1, xlabel="k", ylabel="", xticks=[0.5, 1, 1.5, 2, 2.5, 3], yticks=[0.5, 1], over=0.08)
    a.curve(list(zip(K.tolist(), T2.tolist())), color="series1")
    a.curve(list(zip(K.tolist(), R2.tolist())), color="series2", dash="dashed")
    a.point((0.5, 0.5), color="ink", r=1.3)
    a.label((3, float(T2[-1])), "|t|^2", pos="below left", size="scriptsize", color="series1")
    a.label((3, float(R2[-1])), "|r|^2", pos="above left", size="scriptsize", color="series2")
