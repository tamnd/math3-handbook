"""G9, Chapter 6, fig:mrse-lemma. Level curves of f(x, y) = x^2 + x^3 - y^2 in the coordinates (x, y) and in the Morse chart.

The chart is X = x sqrt(1 + x), Y = y, with f = X^2 - Y^2. The level curves are computed as hyperbolas in (X, Y) and carried
to (x, y) with the inverse function of X. The program checks f on them. The grid of the chart is drawn in both panels.
"""

import numpy as np

from mhb.figlib import FULL, figure

X0, X1, H = -0.36, 0.78, 0.56
LEVELS = [0.02, 0.08, 0.18, 0.32]


def f(x, y):
    return x ** 2 + x ** 3 - y ** 2


def to_x(big):
    """The inverse of X = x sqrt(1 + x) on x > -2/3, by bisection."""
    big = np.asarray(big, float)
    lo, hi = np.full(big.shape, -2 / 3), np.full(big.shape, 2.0)
    for _ in range(60):
        mid = (lo + hi) / 2
        up = mid * np.sqrt(1 + mid) < big
        lo, hi = np.where(up, mid, lo), np.where(up, hi, mid)
    return (lo + hi) / 2


assert X0 > -2 / 3 * np.sqrt(1 / 3)          # the left side is still in the chart


def curves(c):
    """The two branches of X^2 - Y^2 = c inside the window."""
    out = []
    for s in (-1, 1):
        if c > 0:
            y = np.linspace(-H, H, 141)
            x = s * np.sqrt(c + y * y)
        else:
            x = np.linspace(X0, X1, 141)
            y = s * np.sqrt(x * x - c)
        keep = (x >= X0) & (x <= X1) & (abs(y) <= H)
        if keep.sum() > 1:
            out.append(np.stack([x[keep], y[keep]], axis=-1))
    return out


def back(p):
    return np.stack([to_x(p[:, 0]), p[:, 1]], axis=-1)


for lev in LEVELS:
    for c in (lev, -lev):
        for p in curves(c):
            assert np.allclose(f(*back(p).T), c)

ALT = ("Two panels with the level curves of a function near a saddle point. On the left, in the original coordinates, the two "
       "curves of the critical level are bent, and the curves on the left are further apart than those on the right. On the "
       "right, in the new coordinates, the critical level is two straight lines and the other curves are hyperbolas. A square "
       "grid on the right appears on the left as a grid with columns of different widths.")


@figure("g9-mrse-lemma", size=(FULL * 0.95, 2.25), panels=2, alt=ALT)
def lemma(a, b):
    for ax, go in ((a, back), (b, lambda p: p)):
        edge = go(np.array([(X0, 0.0), (X1, 0.0)]))[:, 0]
        ax.view(edge[0], edge[1], -H, H)
        for k in range(-3, 8):
            ax.path(go(np.array([(k / 10, -H), (k / 10, H)])), color="light", width=0.5)
        for k in range(-5, 6):
            ax.path(go(np.array([(X0, k / 10), (X1, k / 10)])), color="light", width=0.5)
        for lev in LEVELS:
            for c, col in ((lev, "series1"), (-lev, "series2")):
                for p in curves(c):
                    ax.path(go(p), color=col, width=1.0)
        for s in (-1, 1):
            t = np.linspace(X0, H, 90)
            ax.path(go(np.stack([t, s * t], axis=-1)), color="ink", width=1.1)
        ax.point((0, 0), color="ink", r=2.0)
    a.label((float(to_x(X1)), -H), "x", pos="right", gap=3)
    a.label((float(to_x(X0)), H), "y", pos="left", gap=3)
    b.label((X1, -H), "X", pos="right", gap=3)
    b.label((X0, H), "Y", pos="left", gap=3)
