"""N24, Chapter 8, fig:rhpr-partial. The partial indices of the triangular matrix and the size of its factor X^-.

The matrix is G(t) with the rows (t, 0) and (eps, 1/t). The program counts the solutions of the homogeneous problem that are 0
at infinity with linear algebra, and it checks G = X^+ X^- for eps != 0 on the circle.
"""

import cmath

import numpy as np

from mhb.figlib import FULL, figure

N = 8


def solutions(eps, m):
    """The dimension of the solutions of Phi^+ = G Phi^- with |Phi| <= M |z|^m at infinity.

    Phi^- has the frequencies n from -N to m. In G Phi^- all coefficients of negative frequencies must be 0."""
    freq = range(-N, m + 1)
    a = np.zeros((2 * (N + 1), 2 * len(freq)))
    for i, n in enumerate(freq):
        for row, col, k, value in ((0, 0, n + 1, 1), (1, 0, n, eps), (1, 1, n - 1, 1)):
            if k < 0:
                a[row * (N + 1) - k - 1, col * len(freq) + i] += value
    return a.shape[1] - np.linalg.matrix_rank(a, tol=1e-9)


def indices(eps):
    """The partial indices, the larger first: the count for m minus the count for m - 1 is the number of kappa_j >= -m."""
    ge = {-m: solutions(eps, m) - solutions(eps, m - 1) for m in range(-3, 4)}
    assert ge[3] == 0 and ge[-3] == 2
    return tuple(max(k for k in ge if ge[k] >= j) for j in (1, 2))


EPS = [k / 4 for k in range(-8, 9)]
assert all(indices(e) == ((0, 0) if e else (1, -1)) for e in EPS)


def minus(eps, t):
    return np.array([[1, 1 / (eps * t)], [0, -1 / eps]])


for _e in (0.2, -0.7, 1.6):
    for _j in range(8):
        _t = cmath.exp(0.8j * _j)
        _g = np.array([[_t, 1], [_e, 0]]) @ minus(_e, _t)
        assert abs(_g - np.array([[_t, 0], [_e, 1 / _t]])).max() < 1e-12
        assert abs(abs(minus(_e, _t)).max() - max(1, 1 / abs(_e))) < 1e-12

ALT = ("Two panels over epsilon from -2 to 2. Left, dots for the partial indices at 17 values: all dots are at the height 0, except "
       "at epsilon = 0, where one dot is at 1 and one at -1. Right, a curve that goes up without a bound on both sides of "
       "epsilon = 0. It has the value 1 for epsilon at most -1 and at least 1.")


@figure("n24-rhpr-partial", size=(FULL * 0.95, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def partial(left, right):
    left.axes(-2, 2, -1.4, 1.5, xlabel=r"\varepsilon", ylabel="", xticks=[-2, -1, 1, 2], yticks=[-1, 1], over=0.4, zero="")
    for e in EPS:
        for k in sorted(set(indices(e))):
            left.point((e, k), color="series2" if e == 0 else "series1", r=1.7)
    left.caption = r"$\kappa_1$ and $\kappa_2$"
    right.axes(-2, 2, 0, 5.3, xlabel=r"\varepsilon", ylabel="", xticks=[-2, -1, 1, 2], yticks=[1, 2, 3], over=0.3, zero="0")
    for s in (-1, 1):
        pts = [(s * e, max(1, 1 / e)) for e in [1 / 5.2 * (5.2 ** (i / 80)) for i in range(81)] + [2]]
        right.curve(pts, color="series1", width=1.3)
    right.caption = "the largest entry of $X^-$"
