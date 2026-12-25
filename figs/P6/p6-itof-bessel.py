"""P6, Chapter 3, fig:itof-bessel. Bessel processes of dimensions 2, 3 and 5 from one Brownian motion in R^5.

A Brownian motion in R^5 from (1, 0, 0, 0, 0) on [0, 2] with 1000 steps from numpy's default generator with the seed
51; R^(d) is the distance of its first d coordinates from 0, the construction of BesselPath in examples/P6/itoformula.
The dashed curves are (1 + d t)^{1/2}. The program checks that no path comes near 0 and that the paths stay in the frame.
"""

import math

import numpy as np
from mhb.figlib import FULL, figure

from _itof import curve, thin

T = np.linspace(0, 2, 1001)
START = np.array([1.0, 0, 0, 0, 0])
Z = math.sqrt(2 / 1000) * np.random.default_rng(51).standard_normal((1000, 5))
X = np.vstack([START, START + np.cumsum(Z, axis=0)])
R = {d: np.sqrt((X[:, :d] ** 2).sum(axis=1)) for d in (2, 3, 5)}

assert all(R[d][0] == 1 for d in R) and min(R[d].min() for d in R) > 0.15 and max(R[d].max() for d in R) < 3
assert np.all(R[2] <= R[3] + 1e-12) and np.all(R[3] <= R[5] + 1e-12)

ALT = ("Three ragged paths start together at the height 1 at the time 0. The paths for dimensions 2 and 3 stay "
       "close together, the one for dimension 2 just below; both fall to about 0.2 near the time 0.75 and then "
       "rise, ending near 1.8 and 1.85 at the time 2. The path for dimension 5 stays above both, with its lowest "
       "value about 0.7 near the time 0.75, and ends near 2.6. Three dashed curves rise from 1 to about 2.2, 2.6 "
       "and 3.3 at the time 2, labelled d = 2, d = 3 and d = 5.")

COLOR = {2: "series1", 3: "series2", 5: "series3"}


@figure("p6-itof-bessel", size=(FULL, 2.3), aspect="auto", alt=ALT)
def bessel(c):
    c.axes(0, 2, 0, 3.4, xlabel="t", ylabel="R_t", xticks=[0.5, 1, 1.5, 2], yticks=[1, 2, 3], over=0.06)
    for d in (2, 3, 5):
        c.path(curve(lambda t, d=d: math.sqrt(1 + d * t), 0, 2), color=COLOR[d], width=0.6, dash="dashed")
        c.curve(thin(T, R[d], 300), color=COLOR[d], width=0.55)
        c.label((2, math.sqrt(1 + 2 * d)), f"d = {d}", pos="right", color=COLOR[d], size="footnotesize")
