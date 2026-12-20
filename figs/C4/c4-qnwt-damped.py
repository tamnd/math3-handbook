"""C4, Chapter 8, fig:qnwt-damped. The two phases of the damped Newton method on
f(x, y) = log(e^{x+y} + e^{-x} + e^{-y}), with f* = log 3 at the origin.

Far from the origin the Hessian of f is close to 0, so the Newton step is huge and the backtracking line search
(alpha = 1/4, beta = 1/2) cuts it down. From (10, 2) the steps are 2^-26, 2^-15 and 1/8, and then 1 at every step;
the Newton decrement goes 1.996e4, 367.2, 2.952, 0.6347, 0.1782, 0.008457, 2.56e-5, 2.318e-10 and in the pure phase
lambda_{k+1} <= lambda_k^2 (TestDampedPhases). From (6, 6) the steps are 2^-20, 1/4, 1, 1 and from (-8, 4) they are
2^-12, 1/2, 1, 1, 1. Pure Newton from (6, 6) jumps to about (-7.3e6, -7.3e6). The program ports the Go code (the
Newton system solved by Cholesky, the stop when lambda^2/2 <= 10^-18), checks these numbers and draws log10 lambda_k
against k for the three starts, with hollow points where the step was shorter than 1."""

import math

from mhb.figlib import WIDE, figure

A = ((1, 1), (-1, 0), (0, -1))


def parts(x):
    z = (x[0] + x[1], -x[0], -x[1])
    m = max(z)
    e = [math.exp(v - m) for v in z]
    s = sum(e)
    return [v / s for v in e], m + math.log(s)


def f(x):
    return parts(x)[1]


def grad(x):
    p, _ = parts(x)
    return tuple(sum(p[i] * A[i][j] for i in range(3)) for j in range(2))


def hess(x):
    p, _ = parts(x)
    g = grad(x)
    return [[sum(p[i] * A[i][a] * A[i][b] for i in range(3)) - g[a] * g[b] for b in range(2)] for a in range(2)]


def newton_direction(H, g):
    """Solve H p = -g by the Cholesky factorization of the 2 by 2 matrix H (here H is positive definite)."""
    l11 = math.sqrt(H[0][0])
    l21 = H[1][0] / l11
    d = H[1][1] - l21 * l21
    assert H[0][0] > 0 and d > 0
    l22 = math.sqrt(d)
    y0 = -g[0] / l11
    y1 = (-g[1] - l21 * y0) / l22
    p1 = y1 / l22
    p = ((y0 - l21 * p1) / l11, p1)
    return p, -(g[0] * p[0] + g[1] * p[1])


def damped(x, alpha=0.25, beta=0.5, eps=1e-18, n=50):
    fx, g = f(x), grad(x)
    steps, dec = [], []
    for _ in range(n):
        p, lam2 = newton_direction(hess(x), g)
        dec.append(math.sqrt(lam2))
        if lam2 / 2 <= eps:
            break
        t = 1.0
        while f((x[0] + t * p[0], x[1] + t * p[1])) > fx - alpha * t * lam2:
            t *= beta
        x = (x[0] + t * p[0], x[1] + t * p[1])
        fx, g = f(x), grad(x)
        steps.append(t)
    return steps, dec, x, fx


RUNS = {(10, 2): damped((10.0, 2.0)), (6, 6): damped((6.0, 6.0)), (-8, 4): damped((-8.0, 4.0))}
S, D, X, FX = RUNS[(10, 2)]
assert S == [2.0**-26, 2.0**-15, 0.125, 1, 1, 1, 1] and abs(FX - math.log(3)) < 1e-15
want = (1.996e4, 367.2, 2.952, 0.6347, 0.1782, 0.008457, 2.56e-5, 2.318e-10)
assert len(D) == len(want) and all(abs(d / w - 1) < 5e-4 for d, w in zip(D, want))
assert all(D[k + 1] <= D[k] ** 2 for k in range(3, len(D) - 1))
assert RUNS[(6, 6)][0] == [2.0**-20, 0.25, 1, 1] and RUNS[(-8, 4)][0] == [2.0**-12, 0.5, 1, 1, 1]
for r in RUNS.values():
    assert abs(r[3] - math.log(3)) < 1e-15 and math.hypot(*r[2]) < 1e-9
p, _ = newton_direction(hess((6.0, 6.0)), grad((6.0, 6.0)))
assert abs(6 + p[0] + 7.2955e6) < 1e3 and abs(6 + p[1] + 7.2955e6) < 1e3

Y0, Y1 = -11.0, 5.0
STYLE = {(10, 2): ("series2", 1.0), (6, 6): ("series1", 0.7), (-8, 4): ("series3", 0.7)}

ALT = ("A plot of the Newton decrement lambda_k on a logarithmic scale against k from 0 to 7, for three starting "
       "points. The main run from (10, 2) starts near 2 times 10^4 and falls to about 3 at k = 2 with three short "
       "damped steps, drawn as hollow dots. From k = 3 every step is a full step, drawn as filled dots, and the "
       "curve plunges: 0.63, 0.18, 0.0085, 2.6 times 10^-5 and 2.3 times 10^-10. The runs from (6, 6) and (-8, 4) "
       "are shorter and show the same pattern: one or two damped steps, then a fast drop.")


@figure("c4-qnwt-damped", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def phases(c):
    c.view(-0.9, 8.0, Y0 - 1.6, Y1 + 1.0)
    c.axes(0, 7.4, Y0, Y1, xlabel="k", ylabel="", origin=(0, Y0), zero="", over=0.35,
           xticks=[0, 1, 2, 3, 4, 5, 6, 7], yticks=[-10, -5, 0, 5],
           yticklabels=["10^{-10}", "10^{-5}", "1", "10^{5}"])
    for y in (-10, -5, 0, 5):
        c.segment((0, y), (7.4, y), color="light", width=0.3)
    c.segment((3, Y0), (3, Y1 + 0.6), color="muted", width=0.5, dash="dotted")
    c.label((1.5, Y1 + 0.6), r"\text{damped}", pos="above", color="muted", size="footnotesize")
    c.label((5.2, Y1 + 0.6), r"\text{pure Newton}", pos="above", color="muted", size="footnotesize")
    for start in ((6, 6), (-8, 4), (10, 2)):
        steps, dec = RUNS[start][0], RUNS[start][1]
        col, w = STYLE[start]
        pts = [(k, math.log10(d)) for k, d in enumerate(dec)]
        c.polyline(pts, color=col, width=w)
        for k, q in enumerate(pts):
            c.point(q, color=col, r=1.5, hollow=k < len(steps) and steps[k] < 1)
    c.label((0, math.log10(D[0])), "(10, 2)", pos="right", color="series2", size="footnotesize", halo=True)
    c.label((0, math.log10(RUNS[(6, 6)][1][0])), "(6, 6)", pos="left", color="series1", size="footnotesize")
    c.label((0, math.log10(RUNS[(-8, 4)][1][0])), "(-8, 4)", pos="left", color="series3", size="footnotesize")
