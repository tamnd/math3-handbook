"""G4, Chapter 10, fig:drc-chains.

Two panels for the torus torus(u, v) of g4kit with theta = u and phi = v. (a) The cycles a (theta runs, phi = pi/2),
b (phi runs, theta = -1) and a + b (theta = phi = t + offsets, once in each direction). (b) The square [0, 2 pi]^2
of the angles with the same loops as segments.

The program checks that omega = (2 + cos theta) d theta - d phi is closed, d/d phi (2 + cos theta) =
d/d theta (-1) = 0, and computes the periods by the trapezoid rule with 4000 steps: 4 pi on a, -2 pi on b and
2 pi on a + b.
"""

import math

import numpy as np

from g4kit import Scene, grid, torus
from mhb.figlib import FULL, figure

TWO_PI = 2 * math.pi
T = np.linspace(0, TWO_PI, 4001)


def P(th, ph):
    return 2 + math.cos(th)


def Qf(th, ph):
    return -1.0


h = 1e-6
for th, ph in [(0.3, 1.1), (2.0, 4.0), (5.0, 0.2)]:
    dP = (P(th, ph + h) - P(th, ph - h)) / (2 * h)
    dQ = (Qf(th + h, ph) - Qf(th - h, ph)) / (2 * h)
    assert abs(dP - dQ) < 1e-9


def period(th, ph, dth, dph):
    vals = [P(th(t), ph(t)) * dth + Qf(th(t), ph(t)) * dph for t in T]
    return float(np.trapezoid(vals, T))


A = (lambda t: t, lambda t: math.pi / 2, 1, 0)
B = (lambda t: -1.0, lambda t: t, 0, 1)
AB = (lambda t: t - 1.0, lambda t: t, 1, 1)
assert abs(period(*A) - 4 * math.pi) < 1e-9
assert abs(period(*B) + 2 * math.pi) < 1e-9
assert abs(period(*AB) - 2 * math.pi) < 1e-9
TOR = grid(torus, 0, TWO_PI, 0, TWO_PI, 36, 14)


def hidden(p, eye, a=2.0, b=0.75):
    """True when the ray from p toward the eye enters the solid torus, so that p is hidden."""
    c = a * np.array([p[0], p[1], 0.0]) / math.hypot(p[0], p[1])
    q = p + 0.02 * (p - c) / b
    for s in np.linspace(0.02, 6.0, 300):
        x = q + s * eye
        if (math.hypot(x[0], x[1]) - a) ** 2 + x[2] ** 2 < b * b:
            return True
    return False


def loop_on_top(ax, eye, pts, **style):
    """Draw the visible runs of a loop on the torus, each as one path, after the surface."""
    run = []
    for p in pts:
        if hidden(p, eye):
            if len(run) > 1:
                ax.path(run, **style)
            run = []
        else:
            run.append(p)
    if len(run) > 1:
        ax.path(run, **style)
ALT = ("Two panels. On the left, a torus with three loops: a around the hole, b around the tube, and a + b "
       "winding once each way. On the right, a square of side 2 pi with a horizontal segment a, a vertical "
       "segment b and a diagonal segment a + b, labelled with the periods 4 pi, minus 2 pi and 2 pi.")
COLS = ("series1", "series2", "series3")


@figure("g4-drc-chains", size=(FULL, 2.4), panels=2, ratios=(1.4, 1), view=(-60, 30), share=False, alt=ALT)
def chains(a, b):
    s = Scene(a)
    s.surface(TOR, color="muted", edge="muted", width=0.05, k=(0.6, 0.9))
    s.draw()
    for (th, ph, _, _), col in zip((A, B, AB), COLS):
        loop_on_top(a, s.cam.eye, [torus(th(t), ph(t)) for t in T[::20]], color=col, width=1.1)
    a.label(np.array([2.42 * math.cos(-2.2), 2.42 * math.sin(-2.2), 0.62]), "a", pos="center", color="series1")
    a.label(torus(-1.0, -0.6), "b", pos="below right", color="series2")
    a.label(torus(-0.2, 0.8), "a + b", pos="right", color="series3")
    b.axes(0, TWO_PI, 0, TWO_PI, xlabel=r"\theta", ylabel=r"\varphi", xticks=(0, TWO_PI), yticks=(0, TWO_PI),
           xticklabels=("0", r"2\pi"), yticklabels=("0", r"2\pi"))
    b.path([(0, TWO_PI), (TWO_PI, TWO_PI), (TWO_PI, 0)], color="muted", width=0.5, dash="dashed")
    b.arrow((0, math.pi / 2), (TWO_PI, math.pi / 2), color="series1", width=1.0, label=r"a: 4\pi", pos="above",
            at=0.68)
    b.arrow((TWO_PI - 1.0, 0), (TWO_PI - 1.0, TWO_PI), color="series2", width=1.0, label=r"b: -2\pi", pos="right",
            at=0.6)
    b.path([(1.0, 0), (TWO_PI, TWO_PI - 1.0)], color="series3", width=1.0, arrow="->")
    b.path([(0, TWO_PI - 1.0), (1.0, TWO_PI)], color="series3", width=1.0, arrow="->")
    b.label((3.6, 2.6), r"a + b: 2\pi", pos="right", color="series3", size="footnotesize", halo=True)
