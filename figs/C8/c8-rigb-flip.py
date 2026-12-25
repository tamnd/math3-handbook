"""C8, Chapter 6, fig:rigb-flip. The components of Omega for I = (1, 2, 3) and Omega(0) = (1e-3, 1, 0).

Runge-Kutta with the step 0.005 for 0 <= t <= 90. The program asserts that E and |M|^2 are constant to 1e-9, that the
three sign changes of Omega_3 (the turning points of Omega_2) for t > 0 are at T_f, 2 T_f, 3 T_f with T_f = 28.731424 of
eq:rigb-flip-example, to 1e-4, and that Omega_1 keeps its sign.
"""

import numpy as np
from rigbkit import euler_field, flip_time, rk4

from mhb.figlib import figure, style

I = np.array([1.0, 2.0, 3.0])
H, N = 0.005, 18000
W = rk4(euler_field(I), (1e-3, 1.0, 0.0), H, N)
E2, M2 = (I * W ** 2).sum(axis=1), ((I * W) ** 2).sum(axis=1)
assert np.abs(E2 / 2 - E2[0] / 2).max() < 1e-9 and np.abs(M2 - M2[0]).max() < 1e-9
TF = flip_time(I, W[0])
assert abs(TF - 28.731424) < 1e-6
Z = W[:, 2]
ROOTS = [(k + Z[k] / (Z[k] - Z[k + 1])) * H for k in range(1, N) if Z[k] * Z[k + 1] < 0]
assert len(ROOTS) == 3 and all(abs(r - (j + 1) * TF) < 1e-4 for j, r in enumerate(ROOTS))
assert W[:, 0].min() > 0

ALT = ("Three curves over the time from 0 to 90. The second component stays near 1, falls quickly to -1 at t = 14, "
       "stays there, and jumps back at t = 43, and again to -1 at t = 72. The first component has a positive peak of height 1 at each jump. "
       "The third component has peaks of height 0.58 with alternating signs. An arrow marks the time T_f between two "
       "turning points.")


@figure("c8-rigb-flip", size=(5.2, 2.6), aspect="auto", alt=ALT)
def flip(c):
    c.axes(0, 90, -1.45, 1.25, xlabel="t", ylabel="", xticks=(), yticks=(-1, 1), over=0.2, zero="")
    ks = range(0, N + 1, 30)
    c.curve([(k * H, W[k, 2]) for k in ks], color="series3", width=style.VECTOR)
    c.curve([(k * H, W[k, 0]) for k in ks], color="series2", width=style.VECTOR)
    c.curve([(k * H, W[k, 1]) for k in ks], color="series1")
    c.label((5, 1), r"\Omega_2", pos="above", size="footnotesize", color="series1", gap=3)
    c.label((16.5, 0.85), r"\Omega_1", pos="right", size="footnotesize", color="series2", gap=3)
    k = round(16.0 / H)
    c.label((16.0, W[k, 2]), r"\Omega_3", pos="right" if W[k, 2] > 0 else "below right", size="footnotesize",
            color="series3", gap=4)
    for x in (TF, 2 * TF):
        c.segment((x, -1.4), (x, 1.1), color="muted", width=style.CTRL, dash="dashed")
    c.arrow((TF, -1.25), (2 * TF, -1.25), color="ink", width=style.CTRL, both=True)
    c.label((1.25 * TF, -1.25), r"T_f = 28.73", pos="below", size="footnotesize", gap=3)
