"""G4, Chapter 9, fig:stk-double-cover.

Two panels. (a) The Moebius band r(u, v) = ((2 + v cos(u/2)) cos u, (2 + v cos(u/2)) sin u, v sin(u/2)), |v| <= 1/2,
with its central circle and small turning circles c + eps (cos s e_a + sin s e_b) at u = 0, pi/2, pi, 3 pi/2, where
e_a = r_u/|r_u| and e_b = r_v/|r_v| at v = 0. The circle carried to u = 2 pi (drawn larger, in the second colour)
sits at the starting point with the opposite sense, since r_v(2 pi, 0) = -r_v(0, 0). (b) The orientation double
cover as the cylinder C(t, v) = (1.6 cos(t/2), 1.6 sin(t/2), v), t in [0, 4 pi], |v| <= 1/2, which covers the band
by (t, v) -> [t, v]. Arcs below its lower edge mark t in [0, 2 pi] and t in [2 pi, 4 pi], and the turning circles at
t = 0, pi, 2 pi, 3 pi all have the same sense.

The program checks that the unit normal n0 at r(0, 0) has n0 . (e_a x e_b) = +1 at u = 0 and -1 at u = 2 pi, and
that on the cylinder the outward normal has a positive product with C_t x C_v at all four circles.
"""

import math

import numpy as np

from g4kit import Scene, grid
from mhb.figlib import FULL, figure


def mob(u, v):
    w = 2 + v * math.cos(u / 2)
    return np.array([w * math.cos(u), w * math.sin(u), v * math.sin(u / 2)])


def frame(f, u, h=1e-6):
    a = (f(u + h, 0) - f(u - h, 0)) / (2 * h)
    b = (f(u, h) - f(u, -h)) / (2 * h)
    return a / np.linalg.norm(a), b / np.linalg.norm(b)


def cyl(t, v):
    return np.array([1.6 * math.cos(t / 2), 1.6 * math.sin(t / 2), v])


def turning(f, u, eps):
    c = f(u, 0)
    ea, eb = frame(f, u)
    return [c + eps * (math.cos(s) * ea + math.sin(s) * eb) for s in np.linspace(0.3, 1.85 * math.pi, 30)]


A0, B0 = frame(mob, 0)
A1, B1 = frame(mob, 2 * math.pi)
N0 = np.cross(A0, B0)
assert abs(N0 @ np.cross(A0, B0) - 1) < 1e-9 and abs(N0 @ np.cross(A1, B1) + 1) < 1e-9
for t in (0, math.pi, 2 * math.pi, 3 * math.pi):
    a, b = frame(cyl, t)
    out = np.array([math.cos(t / 2), math.sin(t / 2), 0.0])
    assert out @ np.cross(a, b) > 0.99
BAND = grid(mob, 0, 2 * math.pi, -0.5, 0.5, 56, 3)
CYL = grid(cyl, 0, 4 * math.pi, -0.5, 0.5, 48, 3)
ALT = ("Two panels. On the left, a Moebius band with its central circle and small circular arrows along it; the "
       "arrow that comes back to the start turns the other way. On the right, a cylinder whose lower edge is "
       "marked by two arcs, each covering half of it, with small circular arrows that all turn the same way.")


def draw_turning(s, pts, col):
    s.curve(pts[:-3], color=col, width=0.9, bias=0.15)
    s.arrow(pts[-4], pts[-1], bias=0.17, color=col, width=0.9)


@figure("g4-stk-double-cover", size=(FULL, 2.3), panels=2, ratios=(1.2, 1), view=(-60, 32), share=False, alt=ALT)
def double_cover(a, b):
    s = Scene(a)
    s.surface(BAND, color="muted", edge="muted", width=0.05, k=(0.6, 0.9), opacity=0.8)
    s.curve([mob(u, 0) for u in np.linspace(0, 2 * math.pi, 120)], color="ink", width=0.5)
    for u in (0, math.pi / 2, math.pi, 3 * math.pi / 2):
        draw_turning(s, turning(mob, u, 0.22), "series1")
    draw_turning(s, turning(mob, 2 * math.pi, 0.36), "series2")
    s.draw()
    s = Scene(b)
    s.surface(CYL, color="muted", edge="muted", width=0.05, k=(0.6, 0.9), opacity=0.8)
    for t0, t1, col in ((0, 2 * math.pi, "series1"), (2 * math.pi, 4 * math.pi, "series2")):
        s.curve([cyl(t, -0.62) for t in np.linspace(t0 + 0.05, t1 - 0.05, 60)], color=col, width=1.0, bias=0.2)
    for t in (0, math.pi, 2 * math.pi, 3 * math.pi):
        draw_turning(s, turning(cyl, t, 0.22), "series1")
    s.draw()
