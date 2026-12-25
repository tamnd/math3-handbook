"""C6, Chapter 2, fig:smpl-sigma-delta. A function, the bits of a sigma-delta converter, and the filtered bits.

f(t) = 0.8 sinc(t) - 0.5 sinc(t - 2) is band-limited to [-1/2, 1/2], and the rate is F = 16. The bits start at
t = -30 with the state 0. The filter is g(t) = 2 sinc(2t) sinc(t). The program checks that the state stays in
[-1, 1], and that the largest error on [-4, 4] is 0.083, the number of the Go program.
"""

import numpy as np

from mhb.figlib import FULL, figure

F, T = 16, 30


def f(t):
    return 0.8 * np.sinc(t) - 0.5 * np.sinc(t - 2)


t = np.arange(-F * T, F * T + 1) / F
q, u, big = np.zeros(len(t)), 0.0, 0.0
for n, x in enumerate(f(t)):
    q[n] = 1.0 if u + x >= 0 else -1.0
    u += x - q[n]
    big = max(big, abs(u))
assert big <= 1


def decode(s):
    d = s[:, None] - t[None, :]
    return (2 * np.sinc(2 * d) * np.sinc(d)) @ q / F


G = np.linspace(-4, 4, 801)
worst = float(np.max(np.abs(decode(G) - f(G))))
assert round(worst, 3) == 0.083, worst

ALT = ("Two panels for times from -2 to 4. Left: a smooth curve with a hill at 0 and a valley at 2, and the bits as "
       "dots at the heights 1 and -1. Near the hill most dots are up, and near the valley most dots are down. Right: "
       "the same curve and the filtered bits, which follow it closely.")
S = np.linspace(-2, 4, 361)


@figure("c6-smpl-sigma-delta", size=(FULL * 0.95, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def sigma_delta(left, right):
    for c, cap in ((left, "the function and the bits"), (right, "the function and the filtered bits")):
        c.axes(-2, 4, -1.1, 1.1, xlabel="t", ylabel="", xticks=[-2, -1, 0, 1, 2, 3, 4], yticks=[-1, 0, 1], over=0.15,
               zero="", origin=(-2, -1.1))
        c.construction((-2, 0), (4, 0))
        c.caption = cap
    left.polyline(list(zip(S.tolist(), f(S).tolist())), color="series2", width=1.0)
    right.polyline(list(zip(S.tolist(), f(S).tolist())), color="series2", width=0.9, dash="dashed")
    right.polyline(list(zip(S.tolist(), decode(S).tolist())), color="series1", width=1.1)
    for a, b in zip(t.tolist(), q.tolist()):
        if -2 <= a <= 4:
            left.point((a, b), r=0.9, color="series1")
