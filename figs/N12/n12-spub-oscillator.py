"""N12, Chapter 4, fig:spub-oscillator. The levels and eigenfunctions of -d^2/dx^2 + 4 pi^2 x^2.

The potential 4 pi^2 x^2 on [-1.6, 1.6], the levels 2 pi (2n + 1) for n = 0, ..., 4, and on each level the normalized
Hermite function e_n(x) = (2 pi)^{1/4} h_n(sqrt(2 pi) x), with h_n the Hermite functions of -d^2/dy^2 + y^2, drawn
with the amplitude scaled by 4 (the horizontal scale is the true one). The program checks the eigenvalue equation by
a difference quotient and the orthonormality of e_0, ..., e_4 by a Riemann sum.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure

PI = math.pi
SCALE = 4.0
XMAX = 1.6
YMAX = 64.0


def hermite_fn(n, y):
    """The normalized Hermite function h_n(y) by the three-term recurrence."""
    h0 = PI ** -0.25 * np.exp(-y * y / 2)
    if n == 0:
        return h0
    h1 = math.sqrt(2) * y * h0
    for m in range(1, n):
        h0, h1 = h1, math.sqrt(2 / (m + 1)) * y * h1 - math.sqrt(m / (m + 1)) * h0
    return h1


def e(n, x):
    return (2 * PI) ** 0.25 * hermite_fn(n, math.sqrt(2 * PI) * x)


def level(n):
    return 2 * PI * (2 * n + 1)


XQ = np.linspace(-6, 6, 24001)
DX = XQ[1] - XQ[0]
G = np.array([[float(np.sum(e(m, XQ) * e(n, XQ)) * DX) for n in range(5)] for m in range(5)])
assert np.abs(G - np.eye(5)).max() < 1e-10
H = 1e-4
for n in range(5):
    for x in (0.1, 0.45, 0.9):
        d2 = (e(n, x + H) - 2 * e(n, x) + e(n, x - H)) / (H * H)
        assert abs(-d2 + 4 * PI * PI * x * x * e(n, x) - level(n) * e(n, x)) < 1e-4, (n, x)
assert level(4) + SCALE * 1.2 < YMAX and abs(level(1) - level(0) - 4 * PI) < 1e-12

ALT = ("A parabola, the potential 4 pi^2 x^2, with five equally spaced levels inside it at 2 pi, 6 pi, 10 pi, "
       "14 pi and 18 pi. On each level a small wave is drawn: a single bump on the lowest level, then waves with one, "
       "two, three and four sign changes, each confined roughly to the part of its level inside the parabola.")


@figure("n12-spub-oscillator", size=(WIDE, 2.6), aspect="auto", alt=ALT)
def oscillator(c):
    c.axes(-XMAX, XMAX, 0, YMAX, xlabel="x", ylabel="", xticks=[-1, 0, 1], origin=(-XMAX, 0),
           yticks=[level(n) for n in range(5)], yticklabels=[r"2\pi", r"6\pi", r"10\pi", r"14\pi", r"18\pi"])
    c.function(lambda x: 4 * PI * PI * x * x, -XMAX, XMAX, n=300, ymax=YMAX, color="muted", width=0.8)
    for n in range(5):
        y = level(n)
        c.path([(-XMAX, y), (XMAX, y)], color="light", width=0.4)
        c.function(lambda x, n=n, y=y: y + SCALE * e(n, x), -XMAX, XMAX, n=400, color="accent", width=1.0)
        c.label((XMAX, y), f"e_{n}", pos="right", size="scriptsize")
