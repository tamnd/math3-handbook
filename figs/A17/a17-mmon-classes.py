"""A17, Chapter 8, fig:mmon-classes. Three operator monotone functions and three increasing functions that fail.

Left panel: sqrt t, log(1 + t) and 2t/(1 + t) on [0, 3]. Right panel: t^(3/2), t^2 and e^t - 1 on [0, 3], cut at the
top of the panel. The method: for each function on the left the program builds the Loewner matrices
L = [f[x_i, x_j]] (divided differences, with f'(x) on the diagonal) at 200 random lists of five points in (0, 3] and
checks that the least eigenvalue is >= -1e-10, as Loewner's test (thm:mmon-loewner-matrix) asks. For each function on
the right it finds two points x, y with det L_f(x, y) < 0, so the function is not monotone of order 2, and it builds a
pair 0 <= A <= B of 2 x 2 matrices with f(B) - f(A) not positive semidefinite: the pair @eq:psdm-pair,
A = [[1, 1], [1, 1]] and B = [[2, 1], [1, 1]], serves for all three functions. It checks by second differences that
the left curves are concave and the right curves convex, as the caption says. It also checks that the leader lines of
the labels do not cross the other curves.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

RNG = np.random.default_rng(8)


def fun(M, f):
    w, V = np.linalg.eigh(M)
    return V @ np.diag(f(w)) @ V.T


def loewner(f, df, xs):
    X, Y = np.meshgrid(xs, xs, indexing="ij")
    with np.errstate(divide="ignore", invalid="ignore"):
        L = (f(X) - f(Y)) / (X - Y)
    d = np.isclose(X, Y)
    L[d] = df(X[d])
    return L


LEFT = [
    (np.sqrt, lambda t: 0.5 / np.sqrt(t), r"\sqrt t", "series1"),
    (np.log1p, lambda t: 1 / (1 + t), r"\log(1 + t)", "series2"),
    (lambda t: 2 * t / (1 + t), lambda t: 2 / (1 + t) ** 2, r"\dfrac{2t}{1 + t}", "series3"),
]
RIGHT = [
    (lambda t: t ** 1.5, lambda t: 1.5 * np.sqrt(t), r"t^{3/2}", "series1"),
    (lambda t: t ** 2, lambda t: 2 * t, r"t^2", "series2"),
    (np.expm1, np.exp, r"e^t - 1", "series3"),
]
for f, df, _, _ in LEFT:
    for _ in range(200):
        xs = RNG.uniform(0.01, 3, 5)
        assert np.min(np.linalg.eigvalsh(loewner(f, df, xs))) > -1e-10
for f, df, _, _ in RIGHT:
    L = loewner(f, df, np.array([0.5, 2.5]))
    assert np.linalg.det(L) < 0
PA = np.array([[1.0, 1.0], [1.0, 1.0]])
PB = np.array([[2.0, 1.0], [1.0, 1.0]])
for f, _, _, _ in RIGHT:
    A, B = PA, PB
    assert np.min(np.linalg.eigvalsh(B - A)) >= -1e-12
    clip = lambda w: np.clip(w, 0, None)
    assert np.min(np.linalg.eigvalsh(fun(B, lambda w: f(clip(w))) - fun(A, lambda w: f(clip(w))))) < -1e-3
S = np.linspace(0.05, 3, 300)
for f, _, _, _ in LEFT:
    assert np.all(np.diff(f(S), 2) < 1e-12)
for f, _, _, _ in RIGHT:
    assert np.all(np.diff(f(S), 2) > -1e-12)

TOP = 2.6
# Labels: (curve index, point on the curve at t = x, the place of the label, its position)
TAGS_L = [(0, 2.5, (2.2, 2.05), "above"), (1, 2.5, (2.2, 0.45), "below"), (2, 3.0, (3.08, 1.5), "right")]
TAGS_R = [(0, 1.5, (2.35, 1.2), "right"), (1, 0.56, (1.85, 0.35), "right"), (2, 0.75, (0.45, 2.0), "above")]


def crosses(seg, f, x0, x1):
    """True if the open segment meets the graph of f on [x0, x1]."""
    (a, b), (c, d) = seg
    s = np.linspace(0.02, 0.98, 400)
    xs, ys = a + s * (c - a), b + s * (d - b)
    ok = (xs >= x0) & (xs <= x1)
    g = ys[ok] - f(xs[ok])
    return bool(np.any(g[:-1] * g[1:] < 0)) or bool(np.any(np.abs(g) < 0.04))


for fs, tags in ((LEFT, TAGS_L), (RIGHT, TAGS_R)):
    for i, x, tag, _ in tags:
        p = (x, fs[i][0](x))
        assert p[1] < TOP
        for j, (g, _, _, _) in enumerate(fs):
            if j != i and tag != (3.08, 1.5):
                assert not crosses((p, tag), g, 0, 3), (i, j)

ALT = ("Two panels with the same axes, t from 0 to 3. Left: three increasing concave curves from the origin, the "
       "square root on top, 2t/(1 + t) in the middle, touching the square root at t = 1, and log(1 + t) at the "
       "bottom. Right: three increasing convex curves from the origin that leave the top of the panel: e^t - 1 "
       "first, then t squared, then t to the power 3/2.")


def panel(cv, fs, tags, title):
    cv.axes(0, 3, 0, TOP, xlabel="t", ylabel="", xticks=[1, 2, 3], yticks=[1, 2], over=0.3)
    for f, _, _, col in fs:
        cv.function(f, 0, 3, n=240, ymax=TOP, color=col)
    for i, x, tag, pos in tags:
        f, _, text, col = fs[i]
        p = (x, f(x))
        if tag != (3.08, 1.5):
            cv.path([tag, p], color=col, width=style.CONSTR)
        cv.label(tag, text, pos=pos, color=col, size="footnotesize")
    cv.caption = title


@figure("a17-mmon-classes", size=(FULL, 2.3), panels=2, alt=ALT)
def classes(a, b):
    panel(a, LEFT, TAGS_L, "operator monotone")
    panel(b, RIGHT, TAGS_R, "not monotone of order 2")
