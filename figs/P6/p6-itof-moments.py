"""P6, Chapter 3, fig:itof-moments. Monte Carlo means of B_t^4 and e^{B_t} against 3t^2 and e^{t/2}.

4000 paths on [0, 2] with 200 steps from numpy's default generator with the seed 61. (a) The sample mean of B_t^4 and
3t^2. (b) The sample mean of e^{B_t} and e^{t/2}. The program checks that both sample means stay within three standard
errors, (96 t^4)^{1/2}/4000^{1/2} and ((e^{2t} - e^t))^{1/2}/4000^{1/2}, of the exact means.
"""

import math

import numpy as np
from mhb.figlib import FULL, figure

from _itof import curve, paths, thin

T = np.linspace(0, 2, 201)
P = paths(np.random.default_rng(61), 4000, 200, 2.0)
M4 = (P ** 4).mean(axis=0)
ME = np.exp(P).mean(axis=0)
SE4 = np.sqrt(96 * T ** 4 / 4000)
SEE = np.sqrt((np.exp(2 * T) - np.exp(T)) / 4000)

assert np.all(np.abs(M4 - 3 * T ** 2) <= 3 * SE4 + 1e-12) and np.all(np.abs(ME - np.exp(T / 2)) <= 3 * SEE + 1e-12)
assert M4.max() < 13 and ME.max() < 2.9

ALT = ("Two panels. In the first one a slightly ragged curve, the sample mean of B to the fourth, rises from 0 to "
       "about 11.9 at the time 2 and stays close to a dashed parabola that ends at 12. In the second one a slightly "
       "ragged curve, the sample mean of e to the B, rises from 1 to about 2.76 and stays close to a dashed "
       "exponential curve that ends at about 2.72.")


@figure("p6-itof-moments", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def moments(a, b):
    a.axes(0, 2, 0, 13, xlabel="t", ylabel="", xticks=[1, 2], yticks=[3, 6, 9, 12], over=0.08)
    a.path(curve(lambda t: 3 * t * t, 0, 2), color="ink", width=0.7, dash="dashed")
    a.curve(thin(T, M4, 200), color="series1", width=0.7)
    b.axes(0, 2, 0, 3, xlabel="t", ylabel="", xticks=[1, 2], yticks=[1, 2, 3], over=0.08)
    b.path(curve(lambda t: math.exp(t / 2), 0, 2), color="ink", width=0.7, dash="dashed")
    b.curve(thin(T, ME, 200), color="series1", width=0.7)
