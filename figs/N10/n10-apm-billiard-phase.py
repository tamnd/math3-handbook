"""N10, Chapter 12, fig:apm-billiard-phase. The phase portrait of the billiard in the ellipse x^2/4 + y^2 = 1.

A point of the phase cylinder is (s, p): s is the arc length of the bounce point from (2, 0), counterclockwise, and
p = -cos alpha, where alpha in (0, pi) is the angle from the tangent to the outgoing direction (apmkit). The program
follows 16 orbits for 120 bounces each, from the top point (0, 1) at the angles alpha = k pi/17, k = 1, ..., 16,
draws the first 24 points of each, and joins all 120 into the curve that the orbit fills (but for the two smallest
ovals, k = 8 and 9). Each orbit stays on a level set of the Joachimsthal integral: the program checks that J varies
by less than 1e-12 along each. Orbits with lambda = 4 J^2 < 1 go round the table (the wavy bands near p = +-1); those
with lambda > 1 rock about the bounce points (0, +-1) of the short axis, the period-2 orbit drawn as two big dots
(elliptic); the period-2 orbit along the long axis, through (+-2, 0), is drawn as hollow dots (hyperbolic). The
program checks the length of the ellipse, 9.688, and that the derivative of the billiard map has determinant 1 at
the start of each orbit, by central differences in (s, p) with step 1e-6, to 1e-6.
"""

import math

import numpy as np

from apmkit import ellipse_arclength, ellipse_bounce

from mhb.figlib import FULL, figure, style
from n10tick import halo_ticks

A, B = 2.0, 1.0
S_OF_T, LEN = ellipse_arclength(A, B)
assert round(LEN, 3) == 9.688


def param(x):
    return math.atan2(x[1] / B, x[0] / A)


def tangent(t):
    tg = np.array([-A * math.sin(t), B * math.cos(t)])
    return tg / np.linalg.norm(tg)


def coords(x, v):
    t = param(x) % (2 * math.pi)
    return float(S_OF_T(t)), -float(np.dot(v, tangent(t)))


def t_of_s(s):
    """Newton's method for S_OF_T(t) = s, with S_OF_T'(t) the speed."""
    s = s % LEN
    t = 2 * math.pi * s / LEN
    for _ in range(30):
        t -= (S_OF_T(t) - s) / math.hypot(A * math.sin(t), B * math.cos(t))
    return t


def state(s, p):
    t = t_of_s(s)
    tg = tangent(t)
    ca, sa = -p, math.sqrt(max(0.0, 1 - p * p))
    return np.array([A * math.cos(t), B * math.sin(t)]), np.array([ca * tg[0] - sa * tg[1], sa * tg[0] + ca * tg[1]])


def step(s, p):
    x, v = state(s, p)
    return coords(*ellipse_bounce(A, B, x, v))


ORBITS = []
for k in range(1, 17):
    al = k * math.pi / 17
    x = np.array([0.0, B])
    v = np.array([math.cos(al) * -1, math.sin(al) * -1])   # the tangent at the top is (-1, 0)
    J0 = x[0] * v[0] / A ** 2 + x[1] * v[1] / B ** 2
    pts = []
    for _ in range(120):
        pts.append(coords(x, v))
        x, v = ellipse_bounce(A, B, x, v)
        assert abs(x[0] * v[0] / A ** 2 + x[1] * v[1] / B ** 2 - J0) < 1e-12
    ORBITS.append((pts, A * A * B * B * J0 * J0))
    s0, p0 = pts[1]
    h = 1e-6
    d = [[(step(s0 + h, p0)[i] - step(s0 - h, p0)[i]) / (2 * h) for i in (0, 1)],
         [(step(s0, p0 + h)[i] - step(s0, p0 - h)[i]) / (2 * h) for i in (0, 1)]]
    d[0][0] = (((step(s0 + h, p0)[0] - step(s0 - h, p0)[0]) + LEN / 2) % LEN - LEN / 2) / (2 * h)
    d[1][0] = (((step(s0, p0 + h)[0] - step(s0, p0 - h)[0]) + LEN / 2) % LEN - LEN / 2) / (2 * h)
    assert abs(d[0][0] * d[1][1] - d[0][1] * d[1][0] - 1) < 1e-6, d

def curves(pts, lam):
    """The level curve that an orbit fills, as polylines: sorted by s when it goes round (lambda < 1), else split
    into the two ovals about (L/4, 0) and (3L/4, 0) and sorted by the angle about their centres."""
    if lam < 1:
        q = sorted(pts)
        return [[(0.0, q[-1][1])] + q + [(LEN, q[0][1])]]
    out = []
    for cs in (LEN / 4, 3 * LEN / 4):
        q = [(s, p) for s, p in pts if abs(s - cs) < LEN / 4]
        q.sort(key=lambda z: math.atan2(z[1], (z[0] - cs) / LEN * 4))
        out.append(q)
    return out


ALT = ("A rectangle, s from 0 to the length 9.69 of the ellipse across and p from -1 to 1 up. Near the top and the "
       "bottom, rows of dots trace wavy lines across the whole width. In the middle, dots trace two families of "
       "nested ovals, centred at two big dots on p = 0 at a quarter and three quarters of the way across; between "
       "the ovals, hollow dots at s = 0, at the middle and at the right end mark where the boundary curves cross.")


@figure("n10-apm-billiard-phase", size=(FULL, 2.3), aspect="auto", alt=ALT)
def phase(c):
    c.view(-0.9, LEN + 0.5, -1.35, 1.3)
    c.axes(0, LEN + 0.1, -1.05, 1.05, xticks=[0, LEN / 4, LEN / 2, 3 * LEN / 4, LEN],
           xticklabels=["0", "", "", "", "9.69"], yticks=[-1, 0, 1], xlabel="s", ylabel="p", zero="",
           origin=(0, -1.05), over=0.2)
    for pts, lam in ORBITS:
        for curve in curves(pts, lam) if lam < 3.9 else ():
            c.path(curve, color="muted", width=style.CTRL, closed=lam > 1)
        for s, p in pts[:24]:
            c.point((s, p), r=1.0, color="accent" if lam > 1 else "ink")
    for s in (LEN / 4, 3 * LEN / 4):
        c.point((s, 0), r=2.2)
    for s in (0, LEN / 2, LEN):
        c.point((s, 0), r=2.2, hollow=True)
    halo_ticks(c)
