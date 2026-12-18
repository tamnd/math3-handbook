"""G4, Chapter 3, fig:sie-normal-forms.

Four panels over the window [-2, 2] x [-1.5, 1.5]. (a) The curve c(s) = (s, 0.5 sin 1.5 s), an immersion of R into
R^2, with the curved grid of the chart psi(x, y) = (x, y - 0.5 sin 1.5 x): the lines x = const and the curves
y = t + 0.5 sin 1.5 x. (b) The same picture after psi: the grid is straight and the curve is the axis y = 0, the
normal form s -> (s, 0) of an immersion. (c) The level curves y - 0.4 x^2 = c of the submersion F(x, y) = y - 0.4 x^2,
parabolas, with the chart phi(x, y) = (x, y - 0.4 x^2) mapping them to (d) the horizontal lines, the normal form
(u, v) -> v of a submersion.

The program checks that psi o c(s) = (s, 0) and F o phi^{-1}(u, v) = v at sample points.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

X0, X1, Y0, Y1 = -2.0, 2.0, -1.5, 1.5
S = np.linspace(X0, X1, 121)
LEVELS = np.arange(-1.0, 1.01, 0.5)


def bump(x):
    return 0.5 * math.sin(1.5 * x)


def psi(p):
    return np.array([p[0], p[1] - bump(p[0])])


def phi_inv(q):
    return np.array([q[0], q[1] + 0.4 * q[0] ** 2])


for s in S:
    assert np.allclose(psi((s, bump(s))), (s, 0.0))
for u in np.linspace(-2, 2, 9):
    for v in np.linspace(-1, 1, 9):
        x, y = phi_inv((u, v))
        assert abs((y - 0.4 * x * x) - v) < 1e-12


def clip(pts):
    out, run = [], []
    for p in pts:
        if X0 - 1e-9 <= p[0] <= X1 + 1e-9 and Y0 - 1e-9 <= p[1] <= Y1 + 1e-9:
            run.append(p)
        elif run:
            out.append(run)
            run = []
    if run:
        out.append(run)
    return [r for r in out if len(r) > 1]


def frame(c):
    c.view(X0, X1, Y0, Y1)
    c.path([(X0, Y0), (X1, Y0), (X1, Y1), (X0, Y1)], color="muted", width=0.4, closed=True)


ALT = ("Four panels in a row. First, a wavy curve with a grid of vertical lines and wavy horizontal lines that "
       "follow it. Second, the same grid made straight, with the curve on the horizontal axis. Third, nested "
       "parabolas opening upward, the level curves of a function. Fourth, the same level curves made into "
       "horizontal lines.")


@figure("g4-sie-normal-forms", size=(FULL, 1.5), panels=4, share=True, alt=ALT)
def normal_forms(a, b, c, d):
    for p in (a, b, c, d):
        frame(p)
    for x in np.arange(-1.5, 1.51, 0.5):
        for p in (a, b):
            p.segment((x, Y0), (x, Y1), color="muted", width=0.4)
    for t in LEVELS:
        if abs(t) > 1e-9:
            for r in clip([(s, t + bump(s)) for s in S]):
                a.path(r, color="muted", width=0.4)
            b.segment((X0, t), (X1, t), color="muted", width=0.4)
    a.curve([(s, bump(s)) for s in S], color="series1")
    b.curve([(X0, 0), (X1, 0)], color="series1")
    for x in np.arange(-1.5, 1.51, 0.5):
        for p in (c, d):
            p.segment((x, Y0), (x, Y1), color="muted", width=0.4)
    for v in LEVELS:
        col, w = ("series1", 1.2) if abs(v) < 1e-9 else ("series4", 0.7)
        for r in clip([(s, v + 0.4 * s * s) for s in S]):
            c.path(r, color=col, width=w)
        d.segment((X0, v), (X1, v), color=col, width=w)
    a.label((1.6, bump(1.6)), "c", pos="above", color="series1", size="footnotesize", gap=4, halo=True)
    c.label((0, 0), "F = 0", pos="below", color="series1", size="footnotesize", halo=True)
