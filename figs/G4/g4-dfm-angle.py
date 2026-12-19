"""G4, Chapter 8, fig:dfm-angle.

Two panels. (a) The plane without the origin, with the level rays of the angle theta at the multiples of pi/6, and
two closed loops: A, the ellipse (0.2 + 1.3 cos s, -0.1 + 0.9 sin s) around the origin, and B, the circle of
radius 0.5 about (1.6, 1.2), which does not go around it. (b) The angle measured continuously along each loop, as a
function of the parameter s in [0, 2 pi]. Along A it grows by 2 pi, the integral of the angle form d theta over A.
Along B it goes up and down and comes back to its start, so the integral over B is 0. A closed form with a nonzero
integral over a closed loop is not exact.

The program checks both integrals of d theta = (x dy - y dx)/(x^2 + y^2) by the trapezoid rule on the periodic
parameter (exact to rounding for these smooth loops), and that the continuous angle (numpy.unwrap of atan2) ends
2 pi above its start along A and at its start along B.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

N = 2000
S = np.linspace(0, 2 * math.pi, N + 1)


def loop_a(s):
    return np.array([0.2 + 1.3 * np.cos(s), -0.1 + 0.9 * np.sin(s)])


def loop_b(s):
    return np.array([1.6 + 0.5 * np.cos(s), 1.2 + 0.5 * np.sin(s)])


def integral(loop):
    x, y = loop(S[:-1])
    h = 1e-6
    dx, dy = (loop(S[:-1] + h) - loop(S[:-1] - h)) / (2 * h)
    return float(np.sum((x * dy - y * dx) / (x * x + y * y)) * (2 * math.pi / N))


IA, IB = integral(loop_a), integral(loop_b)
assert abs(IA - 2 * math.pi) < 1e-8 and abs(IB) < 1e-8
THA = np.unwrap(np.arctan2(*loop_a(S)[::-1]))
THB = np.unwrap(np.arctan2(*loop_b(S)[::-1]))
assert abs(THA[-1] - THA[0] - 2 * math.pi) < 1e-9 and abs(THB[-1] - THB[0]) < 1e-9
assert THA[0] > -0.2 and THB.max() - THB.min() < 0.6
ALT = ("Two panels. On the left, faint rays leave the origin, an ellipse goes around the origin, and a small circle "
       "up and to the right does not. On the right, two graphs over one interval: one rises steadily by two pi, "
       "and the other wiggles a little and comes back to where it began.")


@figure("g4-dfm-angle", size=(FULL, 2.3), panels=2, ratios=(1, 1.15), share=False, alt=ALT)
def angle(a, b):
    a.view(-1.5, 2.35, -1.3, 1.95)
    for k in range(12):
        t = k * math.pi / 6
        a.segment((0, 0), (3.0 * math.cos(t), 3.0 * math.sin(t)), color="light", width=0.4)
    a.path(list(zip(*loop_a(S))), color="series1", width=1.0)
    a.path(list(zip(*loop_b(S))), color="series2", width=1.0)
    for loop, col in ((loop_a, "series1"), (loop_b, "series2")):
        s0 = 0.9
        pts = list(zip(*loop(np.linspace(s0, s0 + 0.35, 12))))
        a.path(pts, color=col, width=1.0, arrow="->")
    a.point((0, 0), r=1.6, hollow=True)
    a.label((0, 0), "0", pos="below left", gap=2.5, size="footnotesize")
    a.label(tuple(loop_a(3.3)), "A", pos="left", gap=3.0, color="series1", size="footnotesize")
    a.label(tuple(loop_b(-0.9)), "B", pos="below right", gap=3.0, color="series2", size="footnotesize")
    b.axes(0, 2 * math.pi + 1.0, -0.5, 2 * math.pi + 0.4, xlabel="s", ylabel=r"\theta",
           xticks=(math.pi, 2 * math.pi), yticks=(math.pi, 2 * math.pi), xticklabels=(r"\pi", r"2\pi"),
           yticklabels=(r"\pi", r"2\pi"))
    b.path(list(zip(S, THA)), color="series1", width=1.0)
    b.path(list(zip(S, THB)), color="series2", width=1.0)
    b.label((S[-1], THA[-1]), "A", pos="right", gap=3.0, color="series1", size="footnotesize")
    b.label((S[-1], THB[-1]), "B", pos="right", gap=3.0, color="series2", size="footnotesize")
