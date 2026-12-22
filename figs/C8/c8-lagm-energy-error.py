"""C8, Chapter 2, fig:lagm-energy-error. The energy error of the double pendulum for three steps.

The start is at rest at theta1 = 2.5, theta2 = 2. The curves are the largest |E(s) - E(0)| with s <= t for the
Runge-Kutta method with the steps 0.02, 0.01 and 0.005 on 0 <= t <= 10. The program asserts the largest errors
1.66e-5, 1.11e-6 and 7.22e-8 of ex:lagm-energy-error, and factors between 12 and 20 for each halving.
"""

import math

import numpy as np
from lagmkit import START, double, double_energy, rk4

from mhb.figlib import figure

HS = (0.02, 0.01, 0.005)
ERR = []
for h in HS:
    run = rk4(double, START, h, round(10 / h))
    ERR.append(np.abs(double_energy(run) - double_energy(run[0])))
MAX = [float(np.max(e)) for e in ERR]
for m, want in zip(MAX, (1.66e-5, 1.11e-6, 7.22e-8)):
    assert abs(m / want - 1) < 5e-3
assert 12 < MAX[0] / MAX[1] < 20 and 12 < MAX[1] / MAX[2] < 20

ALT = ("Three curves over the time from 0 to 10 on a logarithmic scale. They have the same shape, with jumps at the "
       "same times, and lie one below the other at about equal distances of a little more than one power of ten. The "
       "top curve belongs to the step 0.02 and the lowest to the step 0.005.")


@figure("c8-lagm-energy-error", size=(4.8, 2.6), aspect="auto", alt=ALT)
def energy_error(c):
    c.axes(0, 11.2, -12, -4, xlabel="t", ylabel=r"\max_{s \le t}\lvert E(s) - E(0)\rvert", xticks=(2, 4, 6, 8, 10),
           yticks=(-10, -8, -6), yticklabels=("10^{-10}", "10^{-8}", "10^{-6}"), origin=(0, -12), zero="")
    for k, (h, e) in enumerate(zip(HS, ERR)):
        top = np.maximum.accumulate(e)
        step = max(1, round(0.02 / h))
        pts = [(i * h, math.log10(top[i])) for i in range(0, len(top), step) if top[i] > 1e-12]
        c.curve(pts, color=f"series{k + 1}")
        c.label((10, pts[-1][1]), f"h = {h:g}", pos="right", size="footnotesize", gap=2, color=f"series{k + 1}")
