"""G4, Chapter 9, fig:stk-half-space.

Three panels in the half-plane H^2 = {y >= 0}, for the form w = w1 dy + w2 dx of the proof of Stokes's theorem,
with dw = (d_x w1 - d_y w2) dx ^ dy. Both coefficients are bumps supported in the ellipse with centre (0.2, 0.3)
and half-axes 1.4 and 1.0, cut by y >= 0, inside the box [-2, 2] x [0, 2]. (a) The support, shaded by the size of
w2, with horizontal lines run from left to right: the integral of d_x w1 along each is 0. (b) Vertical lines run
upwards, each starting at a dot on the boundary: the integral of d_y w2 along each is -w2(x, 0). (c) The boundary
line run from left to right, with the graph of w2(x, 0) above it and the area under the graph shaded.

The program checks, by sums on a grid, that the integral of dw over the box equals the integral of w2(x, 0) dx
over the line, that the integrals of d_x w1 along the drawn horizontal lines are 0, and that the boundary
orientation of the line for n = 2 is the standard one: det(N, e1) = 1 for the outward normal N = -e2.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

C0, A, B, R = np.array([0.2, 0.3]), 1.4, 1.0, 2.0


def bump(s):
    return np.where(s < 1, np.exp(-1.0 / np.maximum(1 - s, 1e-12)), 0.0)


def sq(x, y):
    return ((x - C0[0]) / A) ** 2 + ((y - C0[1]) / B) ** 2


def w1(x, y):
    return (x + 0.5) * bump(sq(x, y))


def w2(x, y):
    return bump(sq(x, y))


H = 1e-4
xs = np.linspace(-R, R, 801)
ys = np.linspace(0, R, 401)
X, Y = np.meshgrid(xs, ys)
dw = (w1(X + H, Y) - w1(X - H, Y)) / (2 * H) - (w2(X, Y + H) - w2(X, Y - H)) / (2 * H)
lhs = np.trapezoid(np.trapezoid(dw, xs, axis=1), ys)
rhs = np.trapezoid(w2(xs, 0 * xs), xs)
assert rhs > 0.1 and abs(lhs - rhs) < 1e-3 * rhs
LINES = [0.15, 0.45, 0.75, 1.05]
for y0 in LINES:
    g = (w1(xs + H, y0) - w1(xs - H, y0)) / (2 * H)
    assert abs(np.trapezoid(g, xs)) < 1e-6
assert abs(np.linalg.det(np.array([[0, -1], [1, 0]])) - 1) < 1e-12
LEVELS = [(1.0, 8), (0.7, 18), (0.45, 30), (0.2, 45)]
ALT = ("Three panels in the upper half-plane. On the left, a shaded blob touching the bottom edge inside a box, "
       "crossed by horizontal arrows. In the middle, the same blob crossed by upward arrows that start on the "
       "bottom edge. On the right, the bottom edge with an arrow to the right and the graph of a bump above it.")
SIZE, RATIOS = (FULL, 1.9), (1, 1, 1)


def ellipse(s, n=120):
    r = math.sqrt(s)
    return [(C0[0] + A * r * math.cos(t), max(C0[1] + B * r * math.sin(t), 0.0)) for t in np.linspace(0, 2 * math.pi, n)]


def frame(ax):
    ax.view(-2.3, 2.3, -0.5, 2.3)
    ax.path([(-R, 0), (-R, R), (R, R), (R, 0)], color="muted", width=0.6, dash="dashed")
    for s, k in LEVELS:
        ax.path(ellipse(s), color=None, closed=True, fill=f"series1!{k}")
    ax.path([(-2.3, 0), (2.3, 0)], color="ink", width=0.9)


@figure("g4-stk-half-space", size=SIZE, panels=3, ratios=RATIOS, share=False, alt=ALT)
def half_space(a, b, c):
    frame(a)
    for y0 in LINES:
        a.path([(-R, y0), (R, y0)], color="series2", width=0.8, arrow="->")
    frame(b)
    for x0 in (-0.8, -0.2, 0.4, 1.0):
        b.path([(x0, 0), (x0, R)], color="series2", width=0.8, arrow="->")
        b.point((x0, 0), color="series2", r=1.5)
    c.view(-2.3, 2.3, -0.5, 2.3)
    pts = [(x, 4.5 * float(w2(x, 0.0))) for x in np.linspace(-R, R, 161)]
    c.path([(-R, 0)] + pts + [(R, 0)], color=None, closed=True, fill="series1!25")
    c.path(pts, color="series1", width=1.0)
    c.path([(-2.3, 0), (2.3, 0)], color="ink", width=1.0, arrow="->")
    c.label((2.3, 0), "x", pos="below left", gap=2.0, size="footnotesize")
    c.label((C0[0], 4.5 * float(w2(C0[0], 0.0))), r"\omega_2(x, 0)", pos="above", gap=2.0, size="footnotesize",
            color="series1")
