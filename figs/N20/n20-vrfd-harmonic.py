"""N20, Chapter 10, fig:vrfd-harmonic. A minimal graph and the harmonic function with the same values on a circle.

u(x) = log(cos x2 / cos x1) solves the minimal surface equation. For the disc of radius R the harmonic function h is the Fourier series of
the values of u on the circle. The program checks the equation for u, the values on the circle, and that the difference falls faster
than u when R gets smaller.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

RADII = (1.3, 1.0, 0.7)


def u(x, y):
    return np.log(np.cos(y) / np.cos(x))


def minimal(x, y, d=1e-3):
    ux, uy = (u(x + d, y) - u(x - d, y)) / (2 * d), (u(x, y + d) - u(x, y - d)) / (2 * d)
    xx, yy = (u(x + d, y) - 2 * u(x, y) + u(x - d, y)) / d ** 2, (u(x, y + d) - 2 * u(x, y) + u(x, y - d)) / d ** 2
    xy = (u(x + d, y + d) - u(x + d, y - d) - u(x - d, y + d) + u(x - d, y - d)) / (4 * d * d)
    return (1 + uy ** 2) * xx - 2 * ux * uy * xy + (1 + ux ** 2) * yy


assert max(abs(minimal(x, y)) for x, y in ((0.3, 0.2), (0.7, -0.4), (0.1, 0.9))) < 1e-4
N = 4096
W = 2 * np.pi * np.arange(N) / N
COEF = {R: 2 * np.fft.rfft(u(R * np.cos(W), R * np.sin(W))).real[:400] / N for R in RADII}


def h(R, r, w=0.0):
    k = np.arange(1, 400)
    return COEF[R][0] / 2 + float((COEF[R][1:] * (r / R) ** k * np.cos(k * w)).sum())


def on_axis(R, x):
    return h(R, abs(x), 0.0 if x >= 0 else math.pi)


for R in RADII:
    assert all(abs(h(R, R, w) - u(R * math.cos(w), R * math.sin(w))) < 1e-6 for w in (0, 0.4, 1.1, 2.5))
X = {R: np.linspace(-R, R, 121) for R in RADII}
DIFF = {R: np.array([u(x, 0.0) - on_axis(R, x) for x in X[R]]) for R in RADII}
SIZE = [abs(DIFF[R]).max() for R in RADII]
SHARE = [s / u(R, 0.0) for s, R in zip(SIZE, RADII)]
assert SHARE[0] > 2 * SHARE[1] > 4 * SHARE[2] > 0, (SIZE, SHARE)
ALT = ("(a) Two curves in the shape of a cup over the interval from -1.3 to 1.3, both with the value 0 at 0 and the same values at the ends. The solid "
       "curve lies a little below the dashed one between. (b) Three curves of the difference over their intervals. Each is 0 at "
       "the ends and in the middle and has two equal dips. The dips are deep for the radius 1.3, small for 1 and hardly visible for 0.7.")


@figure("n20-vrfd-harmonic", size=(FULL * 0.95, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def draw(a, b):
    a.axes(-1.3, 1.3, 0, 1.3, xlabel="x_1", ylabel="", xticks=[-1, 1], yticks=[0.5, 1], over=0.12)
    a.path([(x, u(x, 0.0)) for x in X[1.3]], color="series1", width=1.3)
    a.path([(x, on_axis(1.3, x)) for x in X[1.3]], color="ink", width=1.0, dash="dashed")
    low = -0.05 * math.ceil(SIZE[0] / 0.05)
    b.axes(-1.3, 1.3, low, 0, xlabel="x_1", ylabel="", xticks=[-1.3, 0, 0.7, 1, 1.3], yticks=[low, low / 2, 0],
           origin=(-1.3, low), over=0.06)
    b.segment((-1.3, 0), (1.3, 0), color="light", width=0.5)
    for k, R in enumerate(RADII):
        b.path(np.stack([X[R], DIFF[R]], axis=1), color=f"series{k + 1}", width=1.3,
               dash=("solid", "dashed", "densely dotted")[k])
