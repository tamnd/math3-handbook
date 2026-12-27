"""P6, Chapter 8, fig:mrep-cube. A path of B and the integrand 3 (B_s^2 + 1 - s) of B_1^3.

The path of ex:mrep-cube: 1000 steps on [0, 1] from SplitMix64 with the seed 2028, the Source of
examples/P6/representation. (a) The path B. (b) The integrand H_s = 3 (B_s^2 + 1 - s) along it, with the value
3 B_1^2 that it reaches at s = 1. The program checks B_1 = 1.1448, the left sum 1.5335 against B_1^3 = 1.5002, and the
range of H of the test TestCube.
"""

import math

import numpy as np
from mhb.figlib import FULL, figure

from _mrep import CUBE_SEED, cube, left_sums, path, thin

N = 1000
T = np.linspace(0, 1, N + 1)
B = path(CUBE_SEED, N)
H = cube(T, B)
S = left_sums(cube, B)

assert math.isclose(B[-1], 1.1448, abs_tol=5e-5) and math.isclose(S[-1], 1.5335, abs_tol=5e-5)
assert math.isclose(B[-1] ** 3, 1.5002, abs_tol=5e-5)
assert math.isclose(H.min(), 0.7174, abs_tol=5e-5) and math.isclose(H.max(), 5.3052, abs_tol=5e-5)
assert math.isclose(H[-1], 3.9314, abs_tol=5e-5) and -1.0 < B.min() and B.max() < 1.35

ALT = ("Two panels over the time interval from 0 to 1. The first one shows a ragged Brownian path that dips to about "
       "-1 near the time 0.37, crosses 0 again near 0.6, rises to about 1.3 and ends at about 1.14. The second one "
       "shows the integrand 3 times (B squared plus 1 minus s) along the same path, with a dotted line at 3. It "
       "starts at 3, peaks at about 4.8 at the bottom of the path, sinks to about 0.7 near the time 0.8 while the "
       "path is near 0, climbs to about 5.3 near the top of the path and ends at about 3.9, marked by a dot labelled "
       "3 B 1 squared.")


@figure("p6-mrep-cube", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def cube_figure(a, b):
    a.axes(0, 1, -1.2, 1.5, xlabel="s", ylabel="B_s", xticks=[0.5, 1], yticks=[-1, 1], over=0.06,
           origin=(0, -1.2), zero="")
    a.path([(0, 0), (1, 0)], color="muted", width=0.3)
    a.curve(thin(T, B, 300), color="series1", width=0.5)
    b.axes(0, 1, 0, 6, xlabel="s", ylabel="H_s", xticks=[0.5, 1], yticks=[1, 3, 5], over=0.06, zero="")
    b.path([(0, 3), (1, 3)], color="muted", width=0.3, dash="dotted")
    b.curve(thin(T, H, 300), color="series2", width=0.5)
    b.point((1, float(H[-1])), label="3B_1^2", pos="right")
