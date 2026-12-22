"""C8, Chapter 2, fig:lagm-chaos. Two double pendulums whose starts differ by 1e-8.

Both start at rest, at (2.5, 2) and at (2.5 + 1e-8, 2). Runge-Kutta, step 0.005, 0 <= t <= 40. The distance is the
length of the difference of (theta1, theta2). The program asserts that it passes 1e-2 near t = 20.5, before t = 30,
and that the energy error of both runs stays below 1e-5.
"""

import math

import numpy as np
from lagmkit import START, double, double_energy, rk4

from mhb.figlib import figure, style

H, N = 0.005, 8000
A = rk4(double, START, H, N)
B = rk4(double, (START[0] + 1e-8, *START[1:]), H, N)
D = np.hypot(A[:, 0] - B[:, 0], A[:, 1] - B[:, 1])
HIT = int(np.argmax(D > 1e-2)) * H
assert abs(HIT - 20.545) < 0.01
for r in (A, B):
    assert np.max(np.abs(double_energy(r) - double_energy(r[0]))) < 1e-5

ALT = ("Two panels over the time from 0 to 40. In the first, two curves for the angle theta two lie on top of each "
       "other up to about time 25 and then go apart. In the second, the distance of the two motions climbs on a "
       "logarithmic scale from ten to the minus eight to more than one, and crosses a dashed line at ten to the "
       "minus two near the time 20.5.")


@figure("c8-lagm-chaos", size=(5.3, 2.5), panels=2, share=False, aspect="auto", alt=ALT)
def chaos(a, b):
    lo, hi = min(A[:, 1].min(), B[:, 1].min()), max(A[:, 1].max(), B[:, 1].max())
    a.axes(0, 42, math.floor(lo) - 1, math.ceil(hi) + 1, xlabel="t", ylabel=r"\theta_2", xticks=(10, 20, 30, 40),
           yticks=[k for k in range(-60, 61, 10) if lo - 1 < k < hi + 1], origin=(0, math.floor(lo) - 1), zero="")
    a.curve([(i * H, A[i, 1]) for i in range(0, N + 1, 12)], color="series1")
    a.path([(i * H, B[i, 1]) for i in range(0, N + 1, 12)], color="series2", width=style.CURVE, dash="dashed")
    b.axes(0, 42, -9, 2, xlabel="t", ylabel=r"\text{distance}", xticks=(10, 20, 30, 40), yticks=(-8, -6, -4, -2, 0),
           yticklabels=("10^{-8}", "10^{-6}", "10^{-4}", "10^{-2}", "1"), origin=(0, -9), zero="")
    b.segment((0, -2), (41, -2), color="muted", width=style.CTRL, dash="dashed")
    b.path([(i * H, math.log10(max(D[i], 1e-9))) for i in range(0, N + 1, 12)], color="ink", width=style.VECTOR)
