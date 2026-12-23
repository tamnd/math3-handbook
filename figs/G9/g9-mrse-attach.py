"""G9, Chapter 6, fig:mrse-attach. The second function F in the proof that a critical point attaches a cell.

In the chart f = c - x^2 + y^2 and F = f - mu(x^2 + 2 y^2), with eps = 1. The function mu has the slope -0.9 up to 1.4 and
goes to 0 at 2, so mu(0) = 1.53 > eps and -1 < mu' <= 0. (a) The set F <= c - eps is f <= c - eps with a strip. (b) The strip
shrinks along vertical segments. The program checks the properties of mu and of F.
"""

import numpy as np

from mhb.figlib import FULL, figure

M, T0, T1 = 0.9, 1.4, 2.0


def mu(t):
    """The integral from t to T1 of M times a function that is 1 up to T0 and a smooth step down to 0 at T1."""
    s = np.clip((np.asarray(t, float) - T0) / (T1 - T0), 0, 1)
    part = (T1 - T0) * (0.5 - (s - s ** 3 + s ** 4 / 2))       # the integral of 1 - 3 s^2 + 2 s^3
    return M * (np.clip(T0 - t, 0, None) + part)


g = np.linspace(0, 3, 3001)
slope = np.diff(mu(g)) / np.diff(g)
assert mu(0) > 1 and abs(mu(2.0)) < 1e-12 and abs(mu(2.7)) < 1e-12 and slope.min() > -1 and slope.max() < 1e-9


def big_f(x, y):
    return -x * x + y * y - mu(x * x + 2 * y * y)


def edge(x):
    """The y >= 0 with F(x, y) = -1. F grows with y, so there is one."""
    lo, hi = 0.0, 3.0
    assert big_f(x, lo) < -1
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if big_f(x, m) < -1 else (lo, m)
    return lo


W, H = 1.95, 1.35
X = np.linspace(-W, W, 261)
TOP = np.array([edge(x) for x in X])
LOW = np.sqrt(np.clip(X * X - 1, 0, None))                     # the boundary of f <= c - eps
assert np.all(TOP >= LOW - 1e-9) and np.allclose(TOP[X * X > 2], LOW[X * X > 2])
ys = np.linspace(-H, H, 201)
xx, yy = np.meshgrid(X, ys)
assert np.array_equal(big_f(xx, yy) <= 1, -xx ** 2 + yy ** 2 <= 1)      # F <= c + eps is f <= c + eps

ALT = ("Two panels with a saddle point at the centre. On the left, two dark regions on the left and on the right are bounded "
       "by branches of a hyperbola. A strip of another colour joins them across the centre. Both lie in a light region that is "
       "bounded above and below by another hyperbola. On the right, only the strip and the two regions. Small vertical arrows "
       "show how the strip shrinks to a horizontal segment e and to the two regions.")


@figure("g9-mrse-attach", size=(FULL * 0.92, 2.1), panels=2, alt=ALT)
def attach(a, b):
    for ax in (a, b):
        ax.view(-W, W, -H, H)
    up = np.sqrt(1 + X * X)
    a.region(list(zip(X, up)) + list(zip(X[::-1], -up[::-1])), color="muted", k=0.90)
    for s in (-1, 1):
        a.path(list(zip(X, s * up)), color="muted", width=0.9)
    for ax in (a, b):
        k = TOP > LOW + 0.012                 # the part of the boundary of the strip that is not on the hyperbola
        ax.region(list(zip(X[k], TOP[k])) + list(zip(X[k][::-1], -TOP[k][::-1])), color="series2", k=0.72)
        for s in (-1, 1):
            y = np.linspace(-H, H, 121)
            hyp = list(zip(s * np.sqrt(1 + y * y), y))
            ax.region(hyp + [(s * 3, H), (s * 3, -H)], color="series1", k=0.78)
            ax.path(hyp, color="series1", width=1.1)
            ax.path(list(zip(X[k], s * TOP[k])), color="series2", width=1.1)
    a.label((0, 0), r"F \leq c - \varepsilon", pos="center", size="footnotesize")
    a.label((0, -1.0), r"X_{c+\varepsilon}", pos="above", gap=5, color="muted")
    for s in (-1, 1):
        a.label((s * 1.62, 0), r"X_{c-\varepsilon}", pos="center", color="series1")
        b.label((s * 1.62, 0), r"X_{c-\varepsilon}", pos="center", color="series1")
    b.segment((-1, 0), (1, 0), color="ink", width=1.6)
    for x in (-0.84, -0.56, -0.28, 0, 0.28, 0.56, 0.84):
        i = int(np.argmin(abs(X - x)))
        for s in (-1, 1):
            b.arrow((x, s * (TOP[i] - 0.01)), (x, s * (LOW[i] + 0.03)), color="series2", width=0.7)
    b.label((0.14, 0), "e", pos="above", gap=5, halo=False)
