"""G3, Chapter 1, fig:scv-spherical.

Viviani's curve gamma(t) = (1 + cos t, sin t, 2 sin(t/2)) on the sphere of radius 2 about the origin O. At the point
p = gamma(1.2) the figure draws the vectors rho N and (rho' sigma) B, where rho = 1/kappa, sigma = 1/tau and rho' is
the derivative of rho by arc length. Their sum leads from p to the centre O, as thm:scv-spherical says. The sphere is
drawn by its outline and its equator, dashed behind.

The method: the frame and kappa, tau come from the exact derivatives (g3kit.frame_of); rho' is a central difference
in t divided by the speed. The program checks that p + rho N + rho' sigma B = O and rho^2 + (rho' sigma)^2 = 4.
"""

import math

import numpy as np

from g3kit import frame_of
from mhb.figlib import figure


def g(t):
    return np.array([1 + math.cos(t), math.sin(t), 2 * math.sin(t / 2)])


def d(t):
    return (np.array([-math.sin(t), math.cos(t), math.cos(t / 2)]),
            np.array([-math.cos(t), -math.sin(t), -0.5 * math.sin(t / 2)]),
            np.array([math.sin(t), -math.cos(t), -0.25 * math.cos(t / 2)]))


def rho(t):
    return 1 / frame_of(*d(t))[3]


T0 = 1.2
P = g(T0)
T, N, B, K, TAU = frame_of(*d(T0))
h = 1e-5
RHOP = (rho(T0 + h) - rho(T0 - h)) / (2 * h) / np.linalg.norm(d(T0)[0])
A = P + N / K
C = A + RHOP / TAU * B
assert np.linalg.norm(C) < 1e-8
assert abs((1 / K) ** 2 + (RHOP / TAU) ** 2 - 4) < 1e-8
VIEW = (-40, 25)
ALT = ("A ball drawn by its outline and its equator. A figure-eight curve runs over its surface. From one point of "
       "the curve an arrow goes along the principal normal into the ball, and a second arrow goes from its tip "
       "along the binormal and ends at the centre of the ball.")


@figure("g3-scv-spherical", size=(3.0, 3.0), view=VIEW, alt=ALT)
def spherical(c):
    cam = c.camera
    c.circle((0, 0), 2.0, color="muted", width=0.6)
    eq = [np.array([2 * math.cos(a), 2 * math.sin(a), 0.0]) for a in np.linspace(0, 2 * math.pi, 200)]
    front = [p for p in eq if p @ cam.eye >= 0]
    back = [p for p in eq if p @ cam.eye < 0]
    c.path(sorted(front, key=lambda p: math.atan2(p @ cam.up, p @ cam.right)), color="muted", width=0.5)
    c.path(sorted(back, key=lambda p: math.atan2(p @ cam.up, p @ cam.right)), color="muted", width=0.5,
           dash="dotted")
    ts = np.linspace(0, 4 * math.pi, 400)
    vis = [g(t) @ cam.eye >= 0 for t in ts]
    i = 0
    while i < len(ts):
        j = i
        while j < len(ts) and vis[j] == vis[i]:
            j += 1
        seg = [g(t) for t in ts[max(i - 1, 0):j]]
        c.path(seg, color="accent", width=1.2 if vis[i] else 0.7, dash="solid" if vis[i] else "dotted")
        i = j
    c.arrow3(P, A, color="ink", width=0.8, label=r"\rho\mathbf{N}", pos="above left")
    c.arrow3(A, C, color="ink", width=0.8, label=r"\rho'\sigma\mathbf{B}", pos="below right")
    c.point(P, r"\boldsymbol{\beta}(s)", pos="above right")
    c.point(C, "O", pos="below left")
