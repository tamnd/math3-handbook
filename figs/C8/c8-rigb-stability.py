"""C8, Chapter 6, fig:rigb-stability. The distance of Omega(t) from three stationary rotations, on a log scale.

Body I = (1, 2, 3), Runge-Kutta with the step 0.002, starts at the distance 1e-3 from (1, 0, 0), (0, 1, 0) and (0, 0, 1).
Near the middle axis the start is (1e-3, 1, 0). The program asserts that the slope of ln(distance) between t = 5 and
t = 8 is sigma = 1/sqrt 3 = 0.57735 to 1e-3, that the distance reaches 1.9, and that the other two distances stay below
2e-3 for 0 <= t <= 20.
"""

import math

import numpy as np
from rigbkit import euler_field, rk4

from mhb.figlib import figure, style

I = np.array([1.0, 2.0, 3.0])
H, N = 0.002, 10000
S = 1 / math.sqrt(3)
e = 1e-3
STARTS = ((np.array([1, 0, 0.0]), np.array([0, 1, 1]) * e / math.sqrt(2)),
          (np.array([0, 1, 0.0]), np.array([1, 0, 0]) * e),
          (np.array([0, 0, 1.0]), np.array([1, 0, 0]) * e))
D = [np.linalg.norm(rk4(euler_field(I), p + q, H, N) - p, axis=1) for p, q in STARTS]
assert all(abs(d[0] - e) < 1e-15 for d in D)
assert abs(math.log(D[1][4000] / D[1][2500]) / 3 - S) < 1e-3
assert D[1].max() > 1.9 and D[0].max() < 2e-3 and D[2].max() < 2e-3

ALT = ("Distances on a logarithmic scale over the time from 0 to 20. The curve for the middle axis starts at 10^-3 and "
       "soon rises along a straight line, parallel to a dashed line of slope sigma, until it levels off near 2 at t = 15. "
       "The curves for the first and the third axis stay between 0.8 and 1.5 times 10^-3.")


@figure("c8-rigb-stability", size=(4.6, 2.7), aspect="auto", alt=ALT)
def stability(c):
    c.axes(0, 20, -3.6, 0.5, xlabel="t", ylabel=r"\text{distance from the axis}", xticks=(5, 10, 15, 20),
           yticks=(-3, -2, -1, 0), yticklabels=("10^{-3}", "10^{-2}", "10^{-1}", "1"), origin=(0, -3.6), zero="")
    c.path([(0, -3), (3 / (S / math.log(10)), 0)], color="ink", width=style.CTRL, dash="dashed")
    for d, col in zip(D, ("series2", "series1", "series3")):
        c.curve([(k * H, math.log10(d[k])) for k in range(0, N + 1, 50)], color=col)
    c.label((7.0, -3 + 7.0 * S / math.log(10)), r"10^{-3}\,e^{\sigma t}", pos="above left", size="footnotesize", gap=3)
    c.label((15.4, 0.02), r"\text{middle axis}", pos="below", size="footnotesize", gap=3, color="series1")
    c.label((12.7, -2.85), r"\text{first axis}", pos="above", size="footnotesize", gap=3, color="series2")
    c.label((12.7, -3), r"\text{third axis}", pos="below", size="footnotesize", gap=3, color="series3")
