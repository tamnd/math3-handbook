"""C4, Chapter 6, fig:gdes-coordinate. Coordinate descent on a quadratic with kappa = 10 whose axes are turned.

The function is f(x) = x^T A x / 2 with A = R diag(1, 10) R^T, where R turns the plane by 30 degrees. So mu = 1,
L = 10, A_11 = 13/4, A_22 = 31/4 and A_12 = -9 sqrt(3)/4. The minimizer is 0 and f* = 0. (On f = (x^2 + 10 y^2)/2
itself coordinate descent ends after one sweep, since that f is a sum of a function of x and a function of y.)
Panel (a) draws the level sets f = f(x_k) for k = 0 and 2 and the first 10 steps of cyclic coordinate descent from
x_0 = (-2.5, -1), which move along the axes in turn: a staircase. Panel (b) plots log10 f(x_k) against k for
k = 0..30: the cyclic order, the mean E f(x_k) of the random order, computed exactly from the second moments
E x_k x_k^T, and the bound (1 - mu/(n L_max))^k f(x_0) of prop:gdes-coordinate with n = 2 and L_max = 31/4.
The program checks A, that every cyclic step after the first lowers f by the factor
A_12^2/(A_11 A_22) = 0.603, that the random mean lowers f by about 0.801 per step, and that the mean stays below
the bound."""

import math

from mhb.figlib import FULL, figure

C, S = math.cos(math.pi / 6), math.sin(math.pi / 6)
A = [[C * C + 10 * S * S, (1 - 10) * C * S], [(1 - 10) * C * S, S * S + 10 * C * C]]
assert abs(A[0][0] - 13 / 4) < 1e-12 and abs(A[1][1] - 31 / 4) < 1e-12
assert abs(A[0][1] + 9 * math.sqrt(3) / 4) < 1e-12
LMAX, MU, N = A[1][1], 1.0, 2
X0 = (-2.5, -1.0)
K = 30


def f(x):
    return 0.5 * (A[0][0] * x[0] ** 2 + 2 * A[0][1] * x[0] * x[1] + A[1][1] * x[1] ** 2)


def coordinate_step(x, i):
    """The exact minimum of f along the coordinate i: x_i <- x_i - (Ax)_i / A_ii."""
    y = list(x)
    y[i] -= (A[i][0] * x[0] + A[i][1] * x[1]) / A[i][i]
    return tuple(y)


PATH = [X0]
for k in range(K):
    PATH.append(coordinate_step(PATH[-1], k % 2))
CYCLIC = [f(p) for p in PATH]
RHO = A[0][1] ** 2 / (A[0][0] * A[1][1])
assert abs(RHO - 0.603) < 1e-3
for k in range(1, K):
    assert abs(CYCLIC[k + 1] / CYCLIC[k] - RHO) < 1e-9


def step_matrix(i):
    m = [[1.0, 0.0], [0.0, 1.0]]
    m[i] = [m[i][j] - A[i][j] / A[i][i] for j in range(2)]
    return m


def conj(m, X):
    """m X m^T for 2 x 2 matrices."""
    mx = [[sum(m[i][k] * X[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    return [[sum(mx[i][k] * m[j][k] for k in range(2)) for j in range(2)] for i in range(2)]


P = [step_matrix(0), step_matrix(1)]
X = [[X0[0] * X0[0], X0[0] * X0[1]], [X0[1] * X0[0], X0[1] * X0[1]]]
RANDOM = []
for k in range(K + 1):
    RANDOM.append(0.5 * sum(A[i][j] * X[j][i] for i in range(2) for j in range(2)))
    X0c, X1c = conj(P[0], X), conj(P[1], X)
    X = [[0.5 * (X0c[i][j] + X1c[i][j]) for j in range(2)] for i in range(2)]
BOUND = [(1 - MU / (N * LMAX)) ** k * CYCLIC[0] for k in range(K + 1)]
assert abs(RANDOM[0] - CYCLIC[0]) < 1e-12 and abs(CYCLIC[0] - 4.2885) < 1e-4
assert all(r <= b + 1e-12 for r, b in zip(RANDOM, BOUND))
assert abs(RANDOM[K] / RANDOM[K - 1] - 0.801) < 1e-3
assert abs(1 - MU / (N * LMAX) - 0.9355) < 1e-4


def level(c, n=160):
    """The ellipse f = c: points r(cos s, sin s) R^T-turned, with 1/2 (u^2 + 10 v^2) = c in turned coordinates."""
    pts = []
    for i in range(n):
        s = 2 * math.pi * i / n
        u, v = math.sqrt(2 * c) * math.cos(s), math.sqrt(2 * c / 10) * math.sin(s)
        pts.append((C * u - S * v, S * u + C * v))
    return pts


for p in level(1.3)[::17]:
    assert abs(f(p) - 1.3) < 1e-9

ALT = ("Two panels. (a) Two nested ellipses tilted up to the right, about three times as long as wide, centred at "
       "the origin. From a point at the lower left, a path of short black segments moves right, then up, then right, "
       "then up, a staircase that climbs along the long axis toward the centre. (b) Three falling lines against the "
       "step number on a logarithmic scale: the cyclic order falls fastest, the mean of the random order falls more "
       "slowly, and the bound falls most slowly.")


@figure("c4-gdes-coordinate", size=(FULL, 2.3), panels=2, aspect="auto", share=False, alt=ALT)
def coordinate(a, b):
    a.aspect = "equal"
    for k in (0, 2):
        a.polygon(level(CYCLIC[k]), color="accent", width=0.7)
    pts = PATH[:11]
    for p, q in zip(pts, pts[1:]):
        a.segment(p, q, color="ink", width=0.9)
    for p in pts[:7]:
        a.point(p, r=1.2)
    a.label(PATH[0], "x_0", pos="left", size="footnotesize")
    a.point((0, 0), color="accent", r=1.4)
    a.label((0, 0), "x^*", pos="right", size="footnotesize", color="accent")
    a.caption = "cyclic order, 10 steps"
    ys = [-6, -4, -2, 0]
    b.axes(0, K, -7, 1, xlabel="k", ylabel="", xticks=[0, 10, 20, 30], yticks=ys,
           yticklabels=[rf"$10^{{{y}}}$" if y else "1" for y in ys], over=1.0, origin=(0, -7), zero="")
    b.curve([(k, math.log10(v)) for k, v in enumerate(CYCLIC)], color="accent")
    b.curve([(k, math.log10(v)) for k, v in enumerate(RANDOM)], color="ink", dash="dashed")
    b.curve([(k, math.log10(v)) for k, v in enumerate(BOUND)], color="muted", dash="dotted")
    b.text((K, math.log10(CYCLIC[K])), "cyclic", pos="right", size="footnotesize", color="accent")
    b.text((K, math.log10(RANDOM[K])), "random, mean", pos="right", size="footnotesize")
    b.text((K, math.log10(BOUND[K])), "bound", pos="right", size="footnotesize", color="muted")
    b.caption = r"$f(x_k)$, logarithmic scale"
