"""A9, Chapter 1, fig:lalg-tangent. The tangent plane of SL_2(R) at the identity, on the symmetric matrices.

The symmetric matrices of SL_2(R) with rows (1 + a, b) and (b, 1 + d) form the surface (1 + a)(1 + d) - b^2 = 1 in
the space with coordinates a, b, d, through the origin I. The surface is drawn by its lines of constant a and of
constant b, as d = (1 + b^2)/(1 + a) - 1. Its tangent plane at the origin is a + d = 0, drawn as a tinted patch, and
the curve e^{th} = diag(e^t, e^{-t}), with a = e^t - 1, b = 0 and d = e^{-t} - 1, lies on the surface and touches the
line of h, the direction (1, 0, -1). The program checks the plane by the gradient at the origin, the curve by the
equation, and its tangent vector by a difference quotient.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure, tint


def g(a, b, d):
    return (1 + a) * (1 + d) - b * b - 1


def d_of(a, b):
    return (1 + b * b) / (1 + a) - 1


EPS = 1e-6
GRAD = np.array([(g(EPS, 0, 0) - g(-EPS, 0, 0)) / (2 * EPS), (g(0, EPS, 0) - g(0, -EPS, 0)) / (2 * EPS),
                 (g(0, 0, EPS) - g(0, 0, -EPS)) / (2 * EPS)])
assert np.allclose(GRAD, [1, 0, 1])                       # the tangent plane is a + d = 0


def curve(t):
    return np.array([math.exp(t) - 1, 0.0, math.exp(-t) - 1])


TS = [-0.45 + 0.9 * k / 60 for k in range(61)]
assert all(abs(g(*curve(t))) < 1e-12 for t in TS)
VEL = (curve(EPS) - curve(-EPS)) / (2 * EPS)
assert np.allclose(VEL, [1, 0, -1])                       # the curve touches the line of h
assert abs(GRAD @ VEL) < 1e-9
AS = [-0.35 + 0.8 * k / 8 for k in range(9)]
BS = [-0.6 + 1.2 * k / 8 for k in range(9)]
assert all(abs(g(a, b, d_of(a, b))) < 1e-12 for a in AS for b in BS)

ALT = ("A curved surface in space with axes a, b and d, drawn as a mesh of thin lines, passing through the origin I. "
       "A tinted flat patch, the plane a + d = 0, touches the surface at I. A thick curve e^{th} runs along the "
       "surface through I, and a dashed line of h along the direction (1, 0, -1) lies in the plane and touches the "
       "curve at I.")


@figure("a9-lalg-tangent", size=(WIDE, 3.0), view=(-60, 20), alt=ALT)
def tangent(c):
    fine = [k / 30 for k in range(31)]
    for a in AS:
        pts = [(a, b, d_of(a, b)) for b in (BS[0] + (BS[-1] - BS[0]) * s for s in fine)]
        for p, q in zip(pts, pts[1:]):
            c.segment3(p, q, color="muted", width=0.4)
    for b in BS:
        pts = [(a, b, d_of(a, b)) for a in (AS[0] + (AS[-1] - AS[0]) * s for s in fine)]
        for p, q in zip(pts, pts[1:]):
            c.segment3(p, q, color="muted", width=0.4)
    c.polygon3([(-0.4, -0.5, 0.4), (0.4, -0.5, -0.4), (0.4, 0.5, -0.4), (-0.4, 0.5, 0.4)], fill="accent", k=0.75,
               opacity=0.6, edge="accent")
    cv = [curve(t) for t in TS]
    for p, q in zip(cv, cv[1:]):
        c.segment3(p, q, color="accent", width=1.6)
    c.segment3((-0.6, 0, 0.6), (0.6, 0, -0.6), color="ink", width=0.8, dash="dashed")
    c.label((0.6, 0, -0.6), "h", pos="right", size="footnotesize")
    c.label(tuple(curve(TS[-1])), "e^{th}", pos="right", size="footnotesize", halo=True)
    c.point((0, 0, 0), label="I", pos="below left", halo=True)
    c.axes3(length=0.9, labels=("a", "b", "d"))
