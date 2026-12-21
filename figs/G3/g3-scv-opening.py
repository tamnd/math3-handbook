"""G3, Chapter 1, fig:scv-opening.

Viviani's curve gamma(t) = (1 + cos t, sin t, 2 sin(t/2)), 0 <= t <= 4 pi, on the sphere of radius 2 about the
origin, with its Frenet frame T, N, B at t = 1, 3.5, 7 and 10 (each vector of length 0.6). The right panel plots
the curvature and the torsion against t.

The method: the frame comes from the exact derivatives by the formulas of thm:scv-any-parameter (g3kit.frame_of).
The program checks the frame against central differences, checks that the curve lies on the sphere, and checks the
closed forms kappa = sqrt(13 + 3 cos t)/(3 + cos t)^(3/2) and tau = 6 cos(t/2)/(13 + 3 cos t).
"""

import math

import numpy as np

from g3kit import derivs, frame_of
from mhb.figlib import FULL, figure


def g(t):
    return np.array([1 + math.cos(t), math.sin(t), 2 * math.sin(t / 2)])


def d(t):
    return (np.array([-math.sin(t), math.cos(t), math.cos(t / 2)]),
            np.array([-math.cos(t), -math.sin(t), -0.5 * math.sin(t / 2)]),
            np.array([math.sin(t), -math.cos(t), -0.25 * math.cos(t / 2)]))


def kappa(t):
    return math.sqrt(13 + 3 * math.cos(t)) / (3 + math.cos(t)) ** 1.5


def tau(t):
    return 6 * math.cos(t / 2) / (13 + 3 * math.cos(t))


for t in np.linspace(0, 4 * math.pi, 37):
    assert abs(np.linalg.norm(g(t)) - 2) < 1e-12
    T, N, B, k, ta = frame_of(*d(t))
    assert abs(k - kappa(t)) < 1e-12 and abs(ta - tau(t)) < 1e-12
    T2, N2, B2, k2, ta2 = frame_of(*derivs(g, t))
    assert abs(k2 - k) < 1e-5 and abs(ta2 - ta) < 1e-5 and np.allclose(N2, N, atol=1e-5)

TIMES = (1.0, 3.5, 7.0, 10.0)
L = 0.6
CURVE = [g(t) for t in np.linspace(0, 4 * math.pi, 500)]
SX, SY = 4 / (4 * math.pi), 2.0     # page units per unit of t and per unit of kappa or tau
ALT = ("Two panels. On the left, a closed space curve shaped like a figure eight bent over a ball, seen from the "
       "side, with three arrows T, N and B at right angles at each of four points. On the right, two graphs over "
       "the interval from 0 to 4 pi: the curvature, which stays between 0.5 and 1.12 with two humps, and the "
       "torsion, which swings between 0.375 and minus 0.375.")


@figure("g3-scv-opening", size=(FULL, 2.6), panels=2, view=(-30, 20), share=False, ratios=(1, 1.15), alt=ALT)
def opening(left, right):
    left.path(CURVE, color="ink", width=1.2, closed=True)
    for i, t in enumerate(TIMES):
        p = g(t)
        T, N, B, _, _ = frame_of(*d(t))
        lab = i == 0
        left.arrow3(p, p + L * T, color="series1", width=0.9, label=r"\mathbf{T}" if lab else None)
        left.arrow3(p, p + L * N, color="series2", width=0.9, label=r"\mathbf{N}" if lab else None)
        left.arrow3(p, p + L * B, color="series3", width=0.9, label=r"\mathbf{B}" if lab else None)
        left.point(p, r=1.4)
    right.axes(0, 4.1, -0.9, 2.4, xlabel="t", ylabel="", xticks=[1, 2, 3, 4],
               xticklabels=[r"\pi", r"2\pi", r"3\pi", r"4\pi"], yticks=[-0.5 * SY, 0.5 * SY, 1 * SY],
               yticklabels=["-0.5", "0.5", "1"], halo=True)
    ts = np.linspace(0, 4 * math.pi, 300)
    right.path([(SX * t, SY * kappa(t)) for t in ts], color="series1", width=1.1)
    right.path([(SX * t, SY * tau(t)) for t in ts], color="series2", width=1.1, dash="dashed")
    right.label((SX * 6.0, SY * kappa(6.0)), r"\kappa", pos="above", color="series1")
    right.label((SX * 2.2, SY * tau(2.2)), r"\tau", pos="above right", color="series2")
    for t in TIMES:
        right.segment((SX * t, -0.85), (SX * t, 2.3), color="light", width=0.4, dash="dotted")
