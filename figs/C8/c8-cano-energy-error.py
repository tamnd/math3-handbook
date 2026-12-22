"""C8, Chapter 8, fig:cano-energy-error. The largest energy error of four methods on the pendulum up to t = 10^4.

The start is q = 1, p = 0. The program asserts the numbers of ex:cano-pendulum-energy, which the Go tests of
examples/C8/symplectic check too, and that the error of RK4 grows by a factor between 9 and 11 from 10^3 to 10^4.
"""

import math

from canokit import explicit_euler, rk4, symplectic_euler, verlet, worst

from mhb.figlib import figure

METHODS = (("explicit Euler", explicit_euler), ("symplectic Euler", symplectic_euler), ("Störmer-Verlet", verlet),
           ("RK4", rk4))
WANT = {(1, 0.1): (0.0226, 0.0226), (1, 0.2): (0.0473, 0.0473), (2, 0.1): (1.06e-3, 1.06e-3),
        (2, 0.2): (4.24e-3, 4.25e-3), (3, 0.1): (5.27e-7, 4.58e-4), (3, 0.2): (1.54e-5, 1.44e-2)}
RUN = {}
for k, (_, step) in enumerate(METHODS):
    for h in (0.1, 0.2):
        n = round(1e4 / h)
        e = worst(step, 1.0, 0.0, h, n)
        ten, end = e[round(10 / h) - 1], e[-1]
        if k == 0:
            assert abs(ten / (0.540 if h == 0.1 else 1.32) - 1) < 5e-3 and end > 100
        else:
            assert abs(ten / WANT[k, h][0] - 1) < 5e-3 and abs(end / WANT[k, h][1] - 1) < 5e-3
        if h == 0.2:
            RUN[k] = e
assert 9 < RUN[3][-1] / RUN[3][round(1e3 / 0.2) - 1] < 11

ALT = ("Four curves over the time from 1 to 10000 with logarithmic scales on both axes. The curve of explicit Euler rises "
       "from about 0.1 to more than 100. The curves of symplectic Euler and Störmer-Verlet are level at about 0.05 and "
       "0.004. The curve of RK4 starts far below them and rises steadily, and it ends above that of Störmer-Verlet.")


@figure("c8-cano-energy-error", size=(5.3, 2.9), aspect="auto", alt=ALT)
def energy_error(c):
    c.axes(0, 5.6, -6, 2.4, xlabel="t", ylabel=r"\max\lvert H - H(0)\rvert", xticks=(1, 2, 3, 4),
           xticklabels=("10", "10^2", "10^3", "10^4"), yticks=(-6, -4, -2, 0, 2),
           yticklabels=("10^{-6}", "10^{-4}", "10^{-2}", "1", "10^2"), origin=(0, -6), zero="", over=0.15)
    for k, (name, _) in enumerate(METHODS):
        e = RUN[k]
        idx = sorted({min(len(e), max(5, round(10 ** (j / 60) / 0.2))) for j in range(0, 241)})
        pts = [(math.log10(i * 0.2), math.log10(e[i - 1])) for i in idx if math.log10(e[i - 1]) > -6]
        c.curve(pts, color=f"series{k + 1}")
        c.text((4, pts[-1][1]), name, pos="right", size="footnotesize", gap=4, color=f"series{k + 1}")
