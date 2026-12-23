"""G9, Chapter 7, fig:hndl-cross. The region between two levels near a saddle, with the handle of eq:hndl-morse-model.

The function is f = c - x^2 + y^2 with eps = 1 and the field (-x, y), whose flow lines are the curves x y = const. The handle is
the image of (u, v) -> (sqrt(1 + v^2/2) u, v/sqrt(2)) on the square |u|, |v| <= 1. The program checks that its two attached sides
lie on f = c - 1, that f <= c + 1/2 on it, and that the flow lines end on f = c + 1.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

W, H = 2.15, 1.62
T = 1 / math.sqrt(2)


def f(x, y):
    return -x * x + y * y


def handle(u, v):
    return np.sqrt(1 + v * v / 2) * u, v * T


v = np.linspace(-1, 1, 81)
for u in (-1, 1):
    assert np.allclose(f(*handle(u, v)), -1)
uu, vv = np.meshgrid(v, v)
assert f(*handle(uu, vv)).max() <= 0.5 + 1e-12

STARTS = [(sx * x, sy * T) for sx in (-1, 1) for sy in (-1, 1) for x in (0.35, 0.75, 1.12)]
STARTS += [(sx * math.sqrt(1 + y * y), sy * y) for sx in (-1, 1) for sy in (-1, 1) for y in (0.95, 1.2)]


def line(p):
    """The flow line (x e^-t, y e^t) from p up to f = 1."""
    k = p[0] * p[1]
    y1 = math.sqrt((1 + math.sqrt(1 + 4 * k * k)) / 2)          # y^2 - k^2/y^2 = 1
    assert np.allclose(f(k / y1, y1), 1) and y1 > abs(p[1])
    y = np.linspace(abs(p[1]), y1, 41)
    return np.stack([k / y * np.sign(p[1]), y * np.sign(p[1])], axis=1)


ALT = ("A saddle point at the crossing of a horizontal and a vertical axis. Dark regions on the left and on the right are bounded "
       "by a hyperbola. A block with straight upper and lower sides joins them across the centre. Curves with arrows start on the "
       "block and on the hyperbola and run up or down to another hyperbola.")


@figure("g9-hndl-cross", size=(FULL * 0.8, 2.9), alt=ALT)
def cross(ax):
    ax.view(-W, W + 0.25, -H - 0.12, H + 0.25)
    x = np.linspace(-W, W, 201)
    up = np.minimum(np.sqrt(1 + x * x), H)
    ax.region(list(zip(x, up)) + list(zip(x[::-1], -up[::-1])), color="muted", k=0.91)
    y = np.linspace(-H, H, 161)
    for s in (-1, 1):
        k = np.sqrt(1 + x * x) <= H
        ax.path(list(zip(x[k], s * up[k])), color="ink", width=1.1)
        hyp = [p for p in zip(s * np.sqrt(1 + y * y), y)]
        ax.region(hyp + [(s * W, H), (s * W, -H)], color="series1", k=0.76)
        ax.path(hyp, color="series1", width=1.2)
    edge = list(zip(*handle(1.0, v))) + list(zip(*handle(-1.0, v[::-1])))
    ax.region(edge, color="series2", k=0.74)
    for s in (-1, 1):
        ax.segment((-math.sqrt(1.5), s * T), (math.sqrt(1.5), s * T), color="series2", width=1.4)
    ax.arrow((-W, 0), (W + 0.2, 0), color="ink", width=0.5, label=r"\mathbf{x}", pos="above")
    ax.arrow((0, -H), (0, H + 0.2), color="ink", width=0.5, label=r"\mathbf{y}", pos="right")
    for p in STARTS:
        c = line(p)
        ax.path(c, color="series3", width=0.8)
        m = len(c) // 2
        ax.path(c[m - 3:m + 1], color="series3", width=0.8, arrow="->")
    ax.point((0, 0), color="ink", r=2.0)
    ax.label((0.33, 0.3), "h_i", pos="center", color="series2", halo=False)
    ax.label((1.74, 0.28), r"X_{c-\varepsilon}", pos="center", color="series1")
    ax.label((-0.52, 1.44), r"f = c + \varepsilon", pos="center", size="footnotesize")
    ax.label((-1.72, -0.28), r"f \leq c - \varepsilon", pos="center", color="series1", size="footnotesize")
