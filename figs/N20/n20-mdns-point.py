"""N20, Chapter 5, fig:mdns-point. The quotient q(x, r) of the Cantor measure at x = 1/4 and at x = 0 against log_3 r.

The program checks the exact extreme values of the text and the period 1 of both curves.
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


def q(x, u):
    r = 3.0 ** u
    return (cantor(x + r) - cantor(x - r)) / (2 * r) ** S


us = np.array(sorted(u for u in set(np.linspace(-3, 0, 1301)) | {math.log(1 / 4, 3) - k for k in range(3)} |
                     {math.log(5 / 12, 3) - k for k in range(3)} | {math.log(2 / 3, 3) - k for k in range(3)} if u >= -3))
CURVES = [(0.25, "series1", 0.5 * 1.2 ** S, 2 ** (S - 1)), (0.0, "series2", 4 ** -S, 2 ** -S)]
DATA = {}
for x, _, low, high in CURVES:
    v = np.array([q(x, u) for u in us])
    assert abs(v.min() - low) < 1e-3 and abs(v.max() - high) < 1e-3 and v.max() < high + 1e-6 and v.min() > low - 1e-3
    for u in np.linspace(-2.9, -1.1, 200):
        assert abs(q(x, u) - q(x, u - 1)) < 3e-3
    DATA[x] = v
ALT = ("Two curves over the axis log to the base 3 of r, from -3 to 0. The upper curve belongs to the point 1/4. It "
       "has a sharp peak at 0.7743 in each period and falls to 0.5610. The lower curve belongs to the point 0 and "
       "runs between 0.4170 and 0.6458. In the first fifth of each period the two curves are the same line.")


@figure("n20-mdns-point", size=(FULL * 0.95, 2.5), aspect="auto", alt=ALT)
def draw(c):
    c.axes(-3, 0, 0.35, 0.8, xlabel=r"\log_3 r", ylabel="q(x, r)", xticks=[-3, -2, -1, 0], yticks=[0.4, 0.5, 0.6, 0.7, 0.8],
           origin=(-3.12, 0.35), over=0.035, zero="")
    for x, color, low, high in CURVES:
        for y in (low, high):
            c.segment((-3.12, y), (0, y), color="muted", width=0.45, dash="dashed")
            c.label((0, y), f"{y:.4f}", pos="right", gap=4, color=color, size="footnotesize")
        c.path(list(zip(us, DATA[x])), color=color, width=1.9 if x else 0.8)
    c.label((math.log(0.25, 3), 2 ** (S - 1)), r"x = \tfrac14", pos="above", gap=4, color="series1")
    c.label((math.log(2 / 3, 3) - 1, 4 ** -S), "x = 0", pos="below", gap=4, color="series2")
