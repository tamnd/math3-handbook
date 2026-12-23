"""N20, Chapter 5, fig:mdns-opening. The quotient q(0, r) of the Cantor measure against log_3 r over four periods.

The program computes the Cantor function from the digits in base 3. It checks the period and the two extreme values.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

S = math.log(2) / math.log(3)


def cantor(t):
    if t <= 0:
        return 0.0
    if t >= 1:
        return 1.0
    total, w = 0.0, 0.5
    for _ in range(48):
        t *= 3
        a = int(t)
        t -= a
        if a == 1:
            return total + w
        total += w * (a // 2)
        w /= 2
    return total


def q(u):
    r = 3.0 ** u
    return cantor(r) / (2 * r) ** S


LOW, HIGH = 4 ** -S, 2 ** -S
us = sorted(set(np.linspace(-4, 0, 1201)) | {math.log(2 / 3, 3) - k for k in range(4)} | {0.0, -1.0, -2.0, -3.0})
vals = [q(min(u, -1e-12)) for u in us]
assert abs(min(vals) - LOW) < 1e-6 and abs(max(vals) - HIGH) < 1e-3
for u in np.linspace(-3.99, -1.01, 300):
    assert abs(q(u) - q(u - 1)) < 2e-3
ALT = ("A curve over the axis log to the base 3 of r, from -4 to 0. In each interval of length 1 it falls smoothly from the upper level "
       "0.6458 to the lower level 0.4170, and then rises again in a zigzag, with many small falls in between. Two dashed lines show the levels.")


@figure("n20-mdns-opening", size=(FULL * 0.95, 2.1), aspect="auto", alt=ALT)
def draw(c):
    c.axes(-4, 0, 0.35, 0.68, xlabel=r"\log_3 r", ylabel="q(0, r)", xticks=[-4, -3, -2, -1, 0], yticks=[0.4, 0.5, 0.6],
           origin=(-4.15, 0.35), over=0.03, zero="")
    for y, t in ((LOW, "4^{-s}"), (HIGH, "2^{-s}")):
        c.segment((-4.15, y), (0, y), color="muted", width=0.5, dash="dashed")
        c.label((0, y), t, pos="right", gap=4)
    c.path(list(zip(us, vals)), color="accent", width=1.1)
