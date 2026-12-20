"""C4, Chapter 8, fig:qnwt-rates. Four methods on Rosenbrock's function.

From (-1.2, 1) on f(x, y) = 100 (y - x^2)^2 + (1 - x)^2 (eq:kkt-rosenbrock) the program runs, as ports of the Go
functions of examples/C4/newton and examples/C4/gradient: damped Newton (alpha = 1e-4, beta = 1/2, the shift of
Direction when the Hessian is not positive definite), BFGS on the inverse Hessian with H_0 scaled after the first
step, L-BFGS with memory m = 5, both with the strong Wolfe search (c1 = 1e-4, c2 = 0.9, doubling from t = 1 and
zoom by bisection), and gradient descent with backtracking (t_0 = 1, beta = 1/2, c = 1e-4). It plots log10 of the
norm of the gradient against k for k <= 50. It checks the counts of TestRosenbrock: the norm first falls below 1e-8
at step 21 for damped Newton, whose first steps are 1 and 1/8, and at step 33 for BFGS (34 steps and 99 values of
f to 1e-10). L-BFGS with m = 5 needs 36 steps, and gradient descent stays above 1e-2 for the first 2434 steps."""

import math

import numpy as np

from mhb.figlib import WIDE, figure

X0 = (-1.2, 1.0)


def F(x):
    return 100 * (x[1] - x[0] ** 2) ** 2 + (1 - x[0]) ** 2


def G(x):
    a = x[1] - x[0] ** 2
    return np.array([-400 * x[0] * a - 2 * (1 - x[0]), 200 * a])


def Hess(x):
    return np.array([[1200 * x[0] ** 2 - 400 * x[1] + 2, -400 * x[0]], [-400 * x[0], 200.0]])


def pos_def(M):
    return M[0, 0] > 0 and M[0, 0] * M[1, 1] - M[0, 1] ** 2 > 0


def damped(alpha=1e-4, beta=0.5, eps=1e-20, n=200):
    x = np.array(X0)
    fx, g = F(x), G(x)
    norms, steps = [np.linalg.norm(g)], []
    for _ in range(n):
        H, t = Hess(x), 1e-3
        while not pos_def(H):            # Direction: shift by 1e-3, 1e-2, ... until Cholesky succeeds
            H, t = Hess(x) + t * np.eye(2), 10 * t
        d = -np.linalg.solve(H, g)
        lam2 = -g @ d
        if lam2 / 2 <= eps:
            break
        t = 1.0
        while F(x + t * d) > fx - alpha * t * lam2:
            t *= beta
        x = x + t * d
        fx, g = F(x), G(x)
        norms.append(np.linalg.norm(g))
        steps.append(t)
    return norms, steps


def wolfe(phi, c1=1e-4, c2=0.9):
    f0, d0 = phi(0.0)
    ev = [1]

    def zoom(lo, hi, flo):
        for _ in range(60):
            t = (lo + hi) / 2
            ft, dt = phi(t)
            ev[0] += 1
            if ft > f0 + c1 * t * d0 or ft >= flo:
                hi = t
            else:
                if abs(dt) <= -c2 * d0:
                    return t
                if dt * (hi - lo) >= 0:
                    hi = lo
                lo, flo = t, ft
        return lo

    tp, fp, t = 0.0, f0, 1.0
    while True:
        ft, dt = phi(t)
        ev[0] += 1
        if ft > f0 + c1 * t * d0 or (tp > 0 and ft >= fp):
            return zoom(tp, t, fp), ev[0]
        if abs(dt) <= -c2 * d0:
            return t, ev[0]
        if dt >= 0:
            return zoom(t, tp, ft), ev[0]
        tp, fp, t = t, ft, 2 * t


def line(x, d):
    return lambda t: (F(x + t * d), G(x + t * d) @ d)


def bfgs(tol=1e-10, n=500):
    x, H = np.array(X0), np.eye(2)
    g = G(x)
    norms, evals = [np.linalg.norm(g)], 0
    while norms[-1] >= tol and len(norms) <= n:
        d = -H @ g
        t, ev = wolfe(line(x, d))
        evals += ev
        s = t * d
        x = x + s
        gn = G(x)
        y, g = gn - g, gn
        sy = s @ y
        if len(norms) == 1:
            H = np.eye(2) * sy / (y @ y)
        V = np.eye(2) - np.outer(y, s) / sy
        H = V.T @ H @ V + np.outer(s, s) / sy
        norms.append(np.linalg.norm(g))
    return norms, evals


def two_loop(g, S, Y):
    q, a = g.copy(), [0.0] * len(S)
    for i in reversed(range(len(S))):
        a[i] = S[i] @ q / (Y[i] @ S[i])
        q = q - a[i] * Y[i]
    r = (S[-1] @ Y[-1] / (Y[-1] @ Y[-1]) if S else 1.0) * q
    for i in range(len(S)):
        r = r + (a[i] - Y[i] @ r / (Y[i] @ S[i])) * S[i]
    return r


def lbfgs(m=5, tol=1e-10, n=500):
    x, S, Y = np.array(X0), [], []
    g = G(x)
    norms = [np.linalg.norm(g)]
    while norms[-1] >= tol and len(norms) <= n:
        d = -two_loop(g, S, Y)
        t, _ = wolfe(line(x, d))
        s = t * d
        x = x + s
        gn = G(x)
        S, Y = (S + [s])[-m:], (Y + [gn - g])[-m:]
        g = gn
        norms.append(np.linalg.norm(g))
    return norms


def gd(n):
    x = np.array(X0)
    g = G(x)
    norms = [np.linalg.norm(g)]
    for _ in range(n):
        fx, gg, t = F(x), g @ g, 1.0
        while F(x - t * g) > fx - 1e-4 * t * gg:
            t *= 0.5
        x = x - t * g
        g = G(x)
        norms.append(np.linalg.norm(g))
    return norms


def first_below(norms, tol):
    return next(k for k, v in enumerate(norms) if v < tol)


NEWTON, NSTEPS = damped()
BFGS, BEVALS = bfgs()
LBFGS = lbfgs()
GD = gd(2500)
assert first_below(NEWTON, 1e-8) == 21 and NSTEPS[:2] == [1.0, 0.125]
assert first_below(BFGS, 1e-8) == 33 and len(BFGS) - 1 == 34 and BEVALS == 99
assert first_below(LBFGS, 1e-8) == 36
assert first_below(GD, 1e-2) == 2435 and min(GD[:51]) > 0.05

K = 50
ALT = ("A plot of log10 of the norm of the gradient against the step k from 0 to 50 for Rosenbrock's function. "
       "Gradient descent wanders between 10^{-1} and 10^2 and stays there. Damped Newton, BFGS and L-BFGS "
       "also wander near 1 at first, and then each falls steeply: damped Newton below 10^{-8} at step 21, BFGS at "
       "step 33 and L-BFGS at step 36.")


@figure("c4-qnwt-rates", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def rates(c):
    c.view(-4, 56, -13.5, 3.6)
    c.axes(0, K, -12, 3, xlabel="k", ylabel="", xticks=[10, 20, 30, 40, 50], yticks=[-12, -8, -4, 0],
           yticklabels=["10^{-12}", "10^{-8}", "10^{-4}", "1"], origin=(0, -12), zero="")
    runs = ((GD[:K + 1], "series1", r"\text{gradient descent}", "above left"),
            (LBFGS, "series2", r"\text{L-BFGS}", "above right"),
            (BFGS, "series3", r"\text{BFGS}", "below left"),
            (NEWTON, "series4", r"\text{Newton}", "left"))
    for vals, col, name, pos in runs:
        pts = [(k, max(math.log10(v), -12)) for k, v in enumerate(vals)]
        c.polyline(pts, color=col, width=1.0)
        c.label(pts[-1], name, pos=pos, color=col, size="footnotesize", halo=True)
