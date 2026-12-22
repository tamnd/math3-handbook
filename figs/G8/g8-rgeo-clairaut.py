"""G8, Chapter 3, fig:rgeo-clairaut.

Geodesics of unit speed on the torus of revolution f(r) = 2 + cos r, from the point r = 0, theta = 0, in both
directions, with c = f(r)^2 theta' equal to 0, 0.8, 1.5 and 2.5. (a) On the torus. (b) In the coordinates theta and
r.

The program solves r'' = f f' theta'^2 and theta' = c/f^2 with the method of Runge and Kutta. It checks that the
speed stays 1 and that the largest |r| is 2 pi/3 for c = 1.5 and pi/3 for c = 2.5.
"""

import math

import numpy as np

from g8lcckit import Scene, grid
from g8rgeokit import parts
from mhb.figlib import FULL, figure

COLORS = {0.0: "series1", 0.8: "series2", 1.5: "series3", 2.5: "series4"}


def f(r):
    return 2 + math.cos(r)


def torus(r, t):
    return np.array([f(r) * math.cos(t), f(r) * math.sin(t), math.sin(r)])


def inside(p):
    return (np.hypot(p[:, 0], p[:, 1]) - 2) ** 2 + p[:, 2] ** 2 < 1 - 1e-9


def solve(c, stop, h=0.005):
    """The points (theta, r) until |theta| or |r| reaches the values in stop."""
    s = np.array([0.0, 0.0, math.sqrt(1 - c * c / 9)])
    rhs = lambda s: np.array([c / f(s[1]) ** 2, s[2], -math.sin(s[1]) * c * c / f(s[1]) ** 3])
    out = [s]
    while s[0] < stop[0] and s[1] < stop[1]:
        k1 = rhs(s)
        k2 = rhs(s + h / 2 * k1)
        k3 = rhs(s + h / 2 * k2)
        k4 = rhs(s + h * k3)
        s = s + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        assert abs(s[2] ** 2 + c * c / f(s[1]) ** 2 - 1) < 1e-9
        out.append(s)
    return np.array(out)[:, :2]


CURVES = {c: solve(c, (math.pi, math.pi)) for c in COLORS}
assert abs(CURVES[1.5][:, 1].max() - 2 * math.pi / 3) < 1e-4 and abs(CURVES[2.5][:, 1].max() - math.pi / 3) < 1e-4
assert CURVES[0.8][-1, 1] >= math.pi and CURVES[0.8][-1, 0] < math.pi
ALT = ("On the left a torus with four curves through a point of its outer equator. One is the circle around the tube, "
       "one goes around the tube on a slant, two wave around the outer equator. On the right the same curves in a "
       "square: a vertical line, a steep curve and two waves that turn back at the dashed heights.")


@figure("g8-rgeo-clairaut", size=(FULL, 2.6), panels=2, ratios=(1.25, 1.0), share=False, view=(25, 48), alt=ALT)
def picture(a, b):
    s = Scene(a)
    s.surface(grid(torus, -math.pi, math.pi, 0, 2 * math.pi, 20, 48), color="light", width=0.05, k=(0.35, 0.95))
    s.draw()
    b.camera = None
    k = math.pi
    b.path([(-k, -k), (k, -k), (k, k), (-k, k)], closed=True, color="muted", width=0.6)
    for y in (2 * k / 3, k / 3):
        for sign in (-1, 1):
            b.path([(-k, sign * y), (k, sign * y)], color="muted", width=0.5, dash="dashed")
    for c, color in COLORS.items():
        q = CURVES[c]
        whole = np.vstack([-q[::-1], q[1:]])[::6]
        for seen, piece in parts(s.cam, [torus(r, t) for t, r in whole], inside):
            if seen:
                a.path(piece, color=color, width=1.4)
        b.path([(t, r) for t, r in whole], color=color, width=1.2)
    a.point(torus(0, 0), r=1.6)
    b.point((0, 0), r=1.6)
    b.label((0, k), "c = 0", pos="above", color="series1", size="footnotesize")
    e = CURVES[0.8][-1]
    b.label((e[0], k), "0.8", pos="above right", color="series2", size="footnotesize")
    i = int(np.argmax(CURVES[1.5][:, 1]))
    b.label(CURVES[1.5][i], "1.5", pos="above", color="series3", size="footnotesize")
    i = int(np.argmax(CURVES[2.5][:, 1]))
    b.label(CURVES[2.5][i], "2.5", pos="below", color="series4", size="footnotesize")
    for y, text in ((k, r"\pi"), (2 * k / 3, r"\frac{2\pi}{3}"), (k / 3, r"\frac{\pi}{3}"), (0, "0"), (-k, r"-\pi")):
        b.label((-k, y), text, pos="left", size="footnotesize")
    b.label((k, -k), r"\theta", pos="below")
    for x, text in ((-k, r"-\pi"), (0, "0")):
        b.label((x, -k), text, pos="below", size="footnotesize")
    b.label((-k, k), "r", pos="above")
