"""G3, Chapter 2, fig:gpc-convex.

Left: the oval (1.3 cos t, sin t + 0.15 cos 2t) with its tangent line at one point; the whole curve lies on one side.
Middle: the simple curve r = 1 - 0.55 ((1 + sin t)/2)^6 + 0.06 cos t in polar coordinates, stretched by 1.3 in x,
with a dent at the top. At the point beta(s0) where the signed curvature is least, the tangent line crosses the curve; the
height function h_{s0} of eq:gpc-height takes its maximum at s1 and its minimum at s2, where the tangents are
parallel to the tangent at s0. Right: the signed curvature of both curves against s/L.

The method: the program computes kappa_s by central differences, and the arc length by the trapezoid rule. It checks
that kappa_s > 0 on the oval and that its heights h_s have one sign, that kappa_s changes sign on the second curve,
that h_{s0} takes both signs, and that T(s1) and T(s2) are +-T(s0). Both curves have rotation index 1.
"""

import math

import numpy as np

from g3kit import plane_kappa, rotation_index
from mhb.figlib import FULL, figure


def oval(t):
    return np.array([1.3 * math.cos(t), math.sin(t) + 0.15 * math.cos(2 * t)])


def dented(t):
    r = 1 - 0.55 * ((1 + math.sin(t)) / 2) ** 6 + 0.06 * math.cos(t)
    return np.array([1.3 * r * math.cos(t), r * math.sin(t)])


TS = np.linspace(0, 2 * math.pi, 1201)


def unit_tangent(g, t, h=1e-6):
    v = (g(t + h) - g(t - h)) / (2 * h)
    return v / np.linalg.norm(v)


def heights(g, t0):
    p, T = g(t0), unit_tangent(g, t0)
    n = np.array([-T[1], T[0]])
    return np.array([(g(t) - p) @ n for t in TS])


def profile(g):
    """The points (s/L, kappa_s) of the curve g."""
    pts = np.array([g(t) for t in TS])
    s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=1))])
    return s / s[-1], np.array([plane_kappa(g, t) for t in TS])


for g in (oval, dented):
    assert abs(rotation_index(g, 0, 2 * math.pi) - 1) < 1e-9
SO, KO = profile(oval)
SD, KD = profile(dented)
assert KO.min() > 0 and KD.min() < 0 < KD.max()
for t in TS[::40]:
    h = heights(oval, t)
    assert h.min() > -1e-9 or h.max() < 1e-9
T_ONE = 0.9                                     # the point of the oval with its tangent line
T0 = TS[int(np.argmin(KD))]                     # the bottom of the dent
H = heights(dented, T0)
assert H.min() < 0 < H.max()
T1, T2 = TS[int(np.argmax(H))], TS[int(np.argmin(H))]
for t in (T1, T2):
    assert abs(abs(unit_tangent(dented, t) @ unit_tangent(dented, T0)) - 1) < 1e-4
SX, SY = 3.0, 0.45    # page units per unit of s/L and of kappa_s
ALT = ("Three panels. Left: an egg-shaped closed curve with one tangent line; the curve lies on one side of it. "
       "Middle: a closed curve with a dent at the top; the tangent line at the bottom of the dent cuts "
       "through the curve, and two short parallel lines touch the curve at its "
       "highest and its lowest point. Right: two graphs of curvature against s over L; the solid one stays "
       "positive, the dashed one dips below zero once.")


def tangent_line(ax, g, t, a, b, **kw):
    p, T = g(t), unit_tangent(g, t)
    ax.segment(p - a * T, p + b * T, **kw)


@figure("g3-gpc-convex", size=(FULL, 2.3), panels=3, share=False, ratios=(1, 1.1, 1.3), alt=ALT)
def convex(a, b, c):
    a.path([oval(t) for t in TS], color="ink", width=1.1, closed=True)
    tangent_line(a, oval, T_ONE, 1.4, 1.0, color="accent", width=0.8)
    a.point(oval(T_ONE), r=1.3)
    b.path([dented(t) for t in TS], color="ink", width=1.1, closed=True)
    tangent_line(b, dented, T0, 1.6, 1.6, color="accent", width=0.8)
    for t in (T1, T2):
        tangent_line(b, dented, t, 0.5, 0.5, color="muted", width=0.7, dash="dashed")
    for t, lab, pos in ((T0, "s_0", "below"), (T1, "s_1", "above"), (T2, "s_2", "below")):
        b.point(dented(t), lab, pos=pos, size="footnotesize", r=1.3, halo=True)
    c.axes(0, SX, (KD.min() - 0.1) * SY, 2.0 * SY, xlabel="", ylabel=r"\kappa_s", xticks=[SX / 2, SX], xticklabels=[
           r"\tfrac12", "1"], yticks=[-2 * SY, SY], yticklabels=["-2", "1"])
    c.label((SX + 0.35, 0), "s/L", pos="above right", size="footnotesize")
    c.path([(SX * s, SY * k) for s, k in zip(SO, KO)], color="ink", width=1.0)
    c.path([(SX * s, SY * k) for s, k in zip(SD, KD)], color="accent", width=1.0, dash="dashed")
