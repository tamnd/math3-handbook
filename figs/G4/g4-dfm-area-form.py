"""G4, Chapter 8, fig:dfm-area-form.

Three panels. (a) The unit sphere S^2 with the coordinate cell of the spherical coordinates x = sin phi cos theta,
y = sin phi sin theta, z = cos phi given by pi/3 <= phi <= pi/2 (from the equator up to the latitude 30 degrees)
and pi/6 <= theta <= pi/3, with the vectors d/d phi and d/d theta at its upper left corner. (b) The same cell in
the chart (phi, theta), drawn with theta across and phi up, a rectangle; its area on the sphere is the integral
of sin phi d phi d theta over it, pi/12. (c) The same cell in the stereographic chart from the north pole, the part
of the annulus 1 <= r <= sqrt 3 between the angles pi/6 and pi/3; its area on the sphere is the integral of
4/(1 + u^2 + v^2)^2 du dv over it, again pi/12.

The program checks that d/d phi x d/d theta = sin phi N with N the outward normal, the area pi/12 of the cell by the
formula of Archimedes (the band area 2 pi h times the share pi/6 / 2 pi), by the integral of sin phi over the
rectangle (Simpson), by the integral of the stereographic density over the sector (Simpson), and that the
stereographic chart sends the cell onto the sector: r = cot(phi/2) runs from sqrt 3 at phi = pi/3 to 1 at
phi = pi/2.
"""

import math

import numpy as np

from g4kit import Scene, grid, sphere, stereo_north
from mhb.figlib import FULL, figure
from mhb.figlib.tikz import BACK, tint

P0, P1 = math.pi / 3, math.pi / 2
T0, T1 = math.pi / 6, math.pi / 3


def X(phi, th):
    return np.array([math.sin(phi) * math.cos(th), math.sin(phi) * math.sin(th), math.cos(phi)])


def simpson(g, a, b, n=200):
    xs = np.linspace(a, b, n + 1)
    w = np.array([1] + [4 if k % 2 else 2 for k in range(1, n)] + [1])
    return float((b - a) / n / 3 * w @ np.array([g(x) for x in xs]))


h = 1e-6
for phi, th in [(1.1, 0.7), (0.4, 2.0), (2.5, -1.0)]:
    xp = (X(phi + h, th) - X(phi - h, th)) / (2 * h)
    xt = (X(phi, th + h) - X(phi, th - h)) / (2 * h)
    assert np.allclose(np.cross(xp, xt), math.sin(phi) * X(phi, th), atol=1e-8)
AREA = math.pi / 12
assert abs(2 * math.pi * (math.cos(P0) - math.cos(P1)) * (T1 - T0) / (2 * math.pi) - AREA) < 1e-12
assert abs((T1 - T0) * simpson(math.sin, P0, P1) - AREA) < 1e-12
R0, R1 = 1.0, math.sqrt(3)
assert abs(1 / math.tan(P0 / 2) - R1) < 1e-12 and abs(1 / math.tan(P1 / 2) - R0) < 1e-12
assert abs((T1 - T0) * simpson(lambda r: 4 * r / (1 + r * r) ** 2, R0, R1) - AREA) < 1e-9
for phi, th in [(P0, T0), (P1, T1), (1.2, 0.8)]:
    u = stereo_north(X(phi, th))
    assert abs(np.linalg.norm(u) - 1 / math.tan(phi / 2)) < 1e-12 and abs(math.atan2(u[1], u[0]) - th) < 1e-12
assert abs(AREA - 0.2618) < 1e-4 and abs(math.sin((P0 + P1) / 2) * (T1 - T0) * (P1 - P0) - 0.2648) < 1e-4
S = grid(sphere, 0, 2 * math.pi, -math.pi / 2, math.pi / 2, 36, 18)
CELL = np.array([[X(phi, th) * 1.003 for th in np.linspace(T0, T1, 7)] for phi in np.linspace(P0, P1, 7)])
ALT = ("Three panels. On the left, a sphere with a small shaded cell just above the equator, bounded by two "
       "meridians and two parallels, with two arrows at one corner of it. In the middle, a long rectangle that is "
       "the map of the sphere in the angle coordinates, with the same cell as a small shaded rectangle. On the "
       "right, the map of the sphere in the stereographic chart, with the cell as a shaded part of a ring.")


def front(pts, eye, s):
    """The parts of a curve on the sphere that face the eye, as separate paths."""
    run = []
    for p in pts + [None]:
        if p is not None and p @ eye > 0:
            run.append(p)
            continue
        if len(run) > 1:
            s.curve(run, color="ink", width=0.4)
        run = []


@figure("g4-dfm-area-form", size=(FULL, 2.2), panels=3, ratios=(1, 1.35, 1), view=(50, 22), share=False, alt=ALT)
def area_form(a, b, c):
    s = Scene(a)
    s.surface(S, color="muted", edge="muted", width=0.05, k=(0.75, 0.92))
    s.draw()
    s.surface(CELL, color="series1", edge=None, width=0, k=(0.45, 0.6))
    eye = s.cam.eye / np.linalg.norm(s.cam.eye)
    for phi in (P0, P1):
        front([X(phi, t) * 1.004 for t in np.linspace(0, 2 * math.pi, 241)], eye, s)
    for th in (T0, T1):
        front([X(p, th) * 1.004 for p in np.linspace(0, math.pi, 121)], eye, s)
    c0 = X(P0, T0) * 1.004
    dphi = np.array([math.cos(P0) * math.cos(T0), math.cos(P0) * math.sin(T0), -math.sin(P0)])
    dth = np.array([-math.sin(P0) * math.sin(T0), math.sin(P0) * math.cos(T0), 0.0])
    s.arrow(c0, c0 + 0.45 * dphi, color="series2", width=0.9, bias=0.3)
    s.arrow(c0, c0 + 0.45 * dth, color="series2", width=0.9, bias=0.3)
    s.dot(c0, r=0.025, bias=0.3)
    s.draw()
    a.label(c0 + 0.45 * dphi, r"\partial_\varphi", pos="left", gap=2.0, size="footnotesize", color="series2")
    a.label(c0 + 0.45 * dth, r"\partial_\theta", pos="above", gap=2.0, size="footnotesize", color="series2")
    b.axes(0, 2 * math.pi, 0, math.pi, xlabel=r"\theta", ylabel=r"\varphi", xticks=(math.pi, 2 * math.pi),
           yticks=(math.pi / 2, math.pi), xticklabels=(r"\pi", r"2\pi"), yticklabels=(r"\pi/2", r"\pi"))
    b.path([(0, math.pi), (2 * math.pi, math.pi), (2 * math.pi, 0)], color="muted", width=0.5)
    b.path([(T0, P0), (T1, P0), (T1, P1), (T0, P1)], color="ink", width=0.5, closed=True,
           fill=tint("series1", 0.45), layer=BACK)
    b.label((math.pi + 0.3, 2.35), r"\sin\varphi\, d\varphi \wedge d\theta", size="footnotesize")
    c.view(-2.0, 2.0, -2.0, 2.0)
    c.circle((0, 0), R0, color="muted", width=0.4)
    c.circle((0, 0), R1, color="muted", width=0.4)
    sector = ([(R0 * math.cos(t), R0 * math.sin(t)) for t in np.linspace(T0, T1, 21)]
              + [(R1 * math.cos(t), R1 * math.sin(t)) for t in np.linspace(T1, T0, 21)])
    c.path(sector, color="ink", width=0.5, closed=True, fill=tint("series1", 0.45), layer=BACK)
    c.segment((-1.9, 0), (1.9, 0), color="muted", width=0.4)
    c.segment((0, -1.9), (0, 1.9), color="muted", width=0.4)
    c.point((0, 0), r=1.2)
    c.label((R0, 0), "1", pos="below right", gap=1.5, size="scriptsize")
    c.label((R1, 0), r"\sqrt 3", pos="below right", gap=3.0, size="scriptsize")
