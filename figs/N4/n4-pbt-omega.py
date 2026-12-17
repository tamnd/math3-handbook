"""N4, Chapter 12, fig:pbt-omega. Three omega-limit sets.

(a) The stable focus x' = -0.2 x + y, y' = -x - 0.2 y, from (1.8, 0): the limit set is the origin. The program
checks that the solution is within 1e-3 of it at t = 40.
(b) r' = r(1 - r^2), theta' = 1 from (0.1, 0): the unit circle.
(c) x' = J grad H - eps H grad H with H = sin x sin y and eps = 0.1, from (pi/2, 1.2), over the time 100. The program
checks that H decreases along the solution, that H < 0.01 at the end, and that in the last fifth of the time the
solution comes within 0.05 of each of the four sides of the square [0, pi]^2, so that it runs near the whole
boundary. The four corners are saddles: the Jacobian there is diag(1, -1) up to sign.
"""

import math

import numpy as np
from n4kit import draw_orbit, frame
from phplkit import jacobian, solve

from mhb.figlib import WIDE, figure, style

EPS = 0.1


def focus(p):
    return np.array([-0.2 * p[0] + p[1], -p[0] - 0.2 * p[1]])


def polar(p):
    q = 1 - p[0] ** 2 - p[1] ** 2
    return np.array([p[0] * q - p[1], p[1] * q + p[0]])


def saddles(p):
    s, c = math.sin, math.cos
    h = s(p[0]) * s(p[1])
    g = np.array([c(p[0]) * s(p[1]), s(p[0]) * c(p[1])])
    return np.array([g[1], -g[0]]) - EPS * h * g


A = solve(focus, (1.8, 0.0), 40.0, 8000)
assert np.linalg.norm(A[-1]) < 1e-3
B = solve(polar, (0.1, 0.0), 12.0, 4000)
C = solve(saddles, (math.pi / 2, 1.2), 100.0, 10000)
HC = np.sin(C[:, 0]) * np.sin(C[:, 1])
assert np.all(np.diff(HC) < 1e-12) and HC[-1] < 0.01
LAST = C[8000:]
for d in (LAST[:, 0], math.pi - LAST[:, 0], LAST[:, 1], math.pi - LAST[:, 1]):
    assert d.min() < 0.05
for q in ((0, 0), (math.pi, 0), (0, math.pi), (math.pi, math.pi)):
    ev = np.sort(np.linalg.eigvals(jacobian(saddles, np.array(q, float))).real)
    assert abs(ev[0] + 1) < 1e-5 and abs(ev[1] - 1) < 1e-5
PI = math.pi

ALT = ("Three panels. Left: a grey orbit spirals into the origin, marked by an accent dot. Middle: a grey orbit "
       "spirals out from near the origin to the accent unit circle. Right: a square with accent sides and accent "
       "dots at its corners; a grey orbit starts inside and winds outwards in ever larger rounded squares towards "
       "the sides.")


@figure("n4-pbt-omega", size=(WIDE, 1.9), panels=3, share=False, alt=ALT)
def omega(a, b, c):
    box = (-2.0, 2.0, -2.0, 2.0)
    frame(a, *box)
    a.caption = "a point"
    draw_orbit(a, A[::8], box, at=0.15, color="muted")
    a.point((0, 0), color="accent", r=2.2)

    frame(b, *box)
    b.caption = "a cycle"
    draw_orbit(b, B[::4], box, at=0.45, color="muted")
    b.circle((0, 0), 1.0, color="accent", width=style.CURVE)
    b.point((0, 0), color="ink", r=1.8)

    pad = 0.35
    c.view(-pad, PI + pad, -pad, PI + pad)
    c.caption = "a cycle of saddles"
    draw_orbit(c, C[::5], (-1, 4, -1, 4), at=0.03, color="muted")
    c.path([(0, 0), (PI, 0), (PI, PI), (0, PI)], color="accent", width=style.CURVE, closed=True)
    for q in ((0, 0), (PI, 0), (PI, PI), (0, PI)):
        c.point(q, color="accent", r=2.0)
