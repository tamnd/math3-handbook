"""G16, Chapter 11, fig:hofr-displace. The shear that displaces the unit disc, and its profile f with f' and f.

r = 1, eta = 0.1 and r1 = 1.1; f'(p) = 2 sqrt(r1^2 - p^2) chi(p) with chi = 1 on [-r, r] and chi = 0 outside
(-r - eta/2, r + eta/2), as in examples/G16/capacities (ShearSpeed). The program asserts that the image of the disc
lies to the right of the disc, that the largest value of f is 3.7206 (the Go test), and that it is below pi r1^2.
"""

import math

import numpy as np

from mhb.figlib import figure


def step(t):
    s = np.clip(t, 1e-3, 1 - 1e-3)
    return np.where(t <= 0, 0.0, np.where(t >= 1, 1.0, 1 / (1 + np.exp(np.clip(1 / s - 1 / (1 - s), -500, 500)))))


R, ETA = 1.0, 0.1
R1 = R + ETA
speed = lambda p: 2 * np.sqrt(np.clip(R1 * R1 - p * p, 0, None)) * step((R + ETA / 2 - np.abs(p)) / (ETA / 2))
P = np.linspace(-1.2, 1.2, 240001)
mid = (P[1:] + P[:-1]) / 2
F = np.concatenate([[0.0], np.cumsum(speed(mid) * np.diff(P))])
assert math.isclose(F[-1], 3.7206, abs_tol=5e-4) and math.pi * R * R < F[-1] < math.pi * R1 * R1
pd = np.linspace(-1, 1, 401)
c = np.sqrt(1 - pd * pd)
assert np.all(speed(pd) - c > c - 1e-12) and np.all((speed(pd) - c)[1:-1] > c[1:-1])
assert math.isclose(speed(np.array(0.0)), 2 * R1)

ALT = ("Two panels. In the first, a gray unit disc and an outlined blue region of the same area that lies beside "
       "it and does not meet it. The blue region is widest at the middle height, from 1.2 to 3.2, and narrows to "
       "corners at its top and bottom. In the second, on one axis, a dashed curve shaped like a dome of height 2.2 "
       "that is 0 outside the interval from -1.05 to 1.05, and a solid orange curve that rises from 0 to a plateau "
       "at about 3.7.")


@figure("g16-hofr-displace", size=(5.2, 2.4), panels=2, share=False, ratios=(1.25, 1), alt=ALT)
def draw(a, b):
    th = np.linspace(0, 2 * math.pi, 241)
    a.region(np.stack([np.cos(th), np.sin(th)], axis=-1), color="muted", k=0.7)
    left = np.stack([speed(pd) - c, pd], axis=-1)
    right = np.stack([speed(pd) + c, pd], axis=-1)
    a.path(np.concatenate([left, right[::-1]]), color="series1", width=1.2, closed=True)
    a.axes(-1.3, 3.5, -1.3, 1.3, xlabel="q", ylabel="p", xticks=(2, 3), yticks=(1,), zero="", over=0.2, halo=("y1",))
    a.view(-1.5, 4.0, -1.45, 1.75)
    b.aspect = "auto"
    b.axes(-1.2, 1.2, 0, 4.0, xlabel="p", ylabel="", xticks=(-1, 0, 1), yticks=(1, 2, 3), zero="",
           origin=(-1.2, 0), over=0.2)
    b.path(np.stack([P, speed(P)], axis=-1)[::400], color="muted", width=1.0, dash="dashed")
    b.path(np.stack([P, F], axis=-1)[::400], color="series2", width=1.4)
    b.view(-1.5, 1.6, -0.45, 4.4)
