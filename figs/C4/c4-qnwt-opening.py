"""C4, Chapter 8, fig:qnwt-opening. Damped Newton and gradient descent on Rosenbrock's function
f(x, y) = (1 - x)^2 + 100 (y - x^2)^2 from (-1.2, 1).

Damped Newton solves the Newton system by Cholesky and backtracks from t = 1 with alpha = 10^-4 and beta = 1/2 until
f(x + t p) <= f(x) - alpha t lambda^2. Gradient descent backtracks from t = 1 with beta = 1/2 and c = 10^-4 (the
Armijo condition of Chapter 6). The program runs both methods as the Go programs do (TestRosenbrock) and checks the
counts: the norm of the gradient first falls below 10^-8 at step 21 for damped Newton and at step 19435 for gradient
descent. Damped Newton takes the steps 1 and 1/8 first and uses 50 values of f. Gradient descent first falls below
10^-2, 10^-4 and 10^-6 at the steps 2435, 8058 and 13756. Panel (a) draws the level curves f = 0.5, 2, 8, 32 and 128
(parametrized as in fig:kkt-rosenbrock) with the two paths; panel (b) draws the norm of the gradient against k on
logarithmic axes."""

import math

from mhb.figlib import FULL, figure


def f(x):
    return 100 * (x[1] - x[0] ** 2) ** 2 + (1 - x[0]) ** 2


def grad(x):
    a = x[1] - x[0] ** 2
    return (-400 * x[0] * a - 2 * (1 - x[0]), 200 * a)


def hess(x):
    return ((1200 * x[0] ** 2 - 400 * x[1] + 2, -400 * x[0]), (-400 * x[0], 200.0))


def cholesky(A):
    if A[0][0] <= 0:
        return None
    l11 = math.sqrt(A[0][0])
    l21 = A[1][0] / l11
    d = A[1][1] - l21 * l21
    return None if d <= 0 else (l11, l21, math.sqrt(d))


def direction(A, g):
    """The Newton direction by Cholesky, with the shift tau I of the Go code when A is not positive definite."""
    L, t = cholesky(A), 1e-3
    while L is None:
        L = cholesky(((A[0][0] + t, A[0][1]), (A[1][0], A[1][1] + t)))
        t *= 10
    l11, l21, l22 = L
    y0 = -g[0] / l11
    y1 = (-g[1] - l21 * y0) / l22
    p1 = y1 / l22
    p = ((y0 - l21 * p1) / l11, p1)
    return p, -(g[0] * p[0] + g[1] * p[1])


def damped(x, alpha, beta, eps, n):
    path, steps, evals = [x], [], 1
    fx, g = f(x), grad(x)
    norms = [math.hypot(*g)]
    for _ in range(n):
        p, lam2 = direction(hess(x), g)
        if lam2 / 2 <= eps:
            break
        t = 1.0
        while f((x[0] + t * p[0], x[1] + t * p[1])) > fx - alpha * t * lam2:
            t *= beta
            evals += 1
        x = (x[0] + t * p[0], x[1] + t * p[1])
        fx, g = f(x), grad(x)
        evals += 2
        steps.append(t)
        path.append(x)
        norms.append(math.hypot(*g))
    return path, steps, evals, norms


def descent(x, n):
    path, norms = [x], []
    for _ in range(n):
        g = grad(x)
        fx, gg = f(x), g[0] ** 2 + g[1] ** 2
        norms.append(math.sqrt(gg))
        t = 1.0
        while True:
            y = (x[0] - t * g[0], x[1] - t * g[1])
            if f(y) <= fx - 1e-4 * t * gg:
                break
            t *= 0.5
        x = y
        path.append(x)
    norms.append(math.hypot(*grad(x)))
    return path, norms


def first_below(v, eps):
    return min(k for k, e in enumerate(v) if e < eps)


NT, STEPS, EVALS, NG = damped((-1.2, 1.0), 1e-4, 0.5, 1e-20, 200)
GD, GG = descent((-1.2, 1.0), 19500)
assert first_below(NG, 1e-8) == 21 and len(STEPS) == 21 and EVALS == 50
assert STEPS[:2] == [1.0, 0.125] and math.hypot(NT[-1][0] - 1, NT[-1][1] - 1) < 1e-8
assert [first_below(GG, e) for e in (1e-2, 1e-4, 1e-6, 1e-8)] == [2435, 8058, 13756, 19435]
assert abs(f(NT[0]) - 24.2) < 1e-12 and abs(f(NT[1]) - 4.732) < 1e-3

LEVELS = (0.5, 2, 8, 32, 128)
N = 720


def level(cv):
    r = math.sqrt(cv)
    pts = []
    for k in range(N):
        s = 2 * math.pi * k / N
        x = 1 - r * math.cos(s)
        pts.append((x, x * x + r / 10 * math.sin(s)))
    assert all(abs(f(p) - cv) < 1e-9 * cv for p in pts)
    return pts


GDSHOW = GD[:40] + GD[40:19436:60]
Y0, Y1 = -9.5, 3.0

ALT = ("Two panels. (a) The banana shaped level curves of Rosenbrock's function around the minimizer (1, 1). The "
       "damped Newton path starts at (-1.2, 1), goes down the left arm of the valley, crosses near the origin and "
       "climbs the right arm to (1, 1) in 21 steps. The gradient descent path starts at the same point, zigzags in "
       "place near (-1, 1), jumps across to (0.87, 0.90) at step 31, and then crawls along the floor of the valley. "
       "(b) The norm of the gradient against k, both on logarithmic scales. The Newton curve moves up and down "
       "around 10 at first and then drops to below 10^-8 by k = 21. The gradient descent curve falls slowly and "
       "reaches 10^-8 at k = 19435.")


@figure("c4-qnwt-opening", size=(FULL, 2.4), panels=2, share=False, aspect="auto", alt=ALT)
def opening(a, b):
    a.view(-1.6, 1.75, -0.45, 1.75)
    a.axes(-1.5, 1.5, -0.3, 1.5, xlabel="x", ylabel="y", xticks=[-1, 1], yticks=[1], over=0.15)
    for cv in LEVELS:
        a.polygon(level(cv), color="light", width=0.6)
    a.polyline(GDSHOW, color="series1", width=0.7)
    a.polyline(NT, color="series2", width=1.0)
    for p in NT:
        a.point(p, color="series2", r=1.1)
    a.point(NT[0], color="ink", r=1.4)
    a.label(NT[0], "x_0", pos="above left", size="footnotesize", halo=True)
    a.point((1, 1), color="ink", r=1.4)
    a.label((1, 1), "x^*", pos="right", size="footnotesize", halo=True)
    a.label(NT[6], r"\text{Newton}", pos="below left", color="series2", size="footnotesize", halo=True)
    mid = ((GD[30][0] + GD[31][0]) / 2, (GD[30][1] + GD[31][1]) / 2)
    a.label(mid, r"\text{gradient descent}", pos="below", color="series1", size="footnotesize", halo=True)
    a.caption = "the two paths"
    b.view(-0.5, 4.75, Y0 - 1.2, Y1 + 0.5)
    b.axes(0, 4.3, Y0, Y1, xlabel="k", ylabel="", origin=(0, Y0), zero="", over=0.25,
           xticks=[0, 1, 2, 3, 4], xticklabels=["1", "10", "10^{2}", "10^{3}", "10^{4}"],
           yticks=[-8, -4, 0], yticklabels=["10^{-8}", "10^{-4}", "1"])
    b.segment((0, -8), (4.3, -8), color="muted", width=0.4, dash="dashed")
    b.polyline([(math.log10(k), math.log10(NG[k])) for k in range(1, len(NG))], color="series2", width=1.0)
    ks = sorted({round(10 ** (j / 60)) for j in range(0, 258)} | {19435})
    b.polyline([(math.log10(k), math.log10(GG[k])) for k in ks], color="series1", width=1.0)
    b.label((1.3, -5), r"\text{Newton}", pos="right", color="series2", size="footnotesize")
    b.label((2.55, 0.2), r"\text{gradient descent}", pos="above right", color="series1",
            size="footnotesize")
    b.caption = r"$\lVert \nabla f(x_k) \rVert$ against $k$"
