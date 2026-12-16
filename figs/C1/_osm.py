"""C1, helpers of the figure programs of Chapter 10. They follow the Go functions of examples/C1/ode: Euler's
method, Heun's method, the midpoint method, the classical Runge-Kutta method, an explicit Runge-Kutta step for any
tableau, the Dormand-Prince pair 5(4) with step size control, the implicit Euler and trapezoidal methods with
Newton's method, the symplectic Euler method and the Arenstorf problem. States are numpy arrays."""

import math

import numpy as np


def euler(f, t, y, h):
    return y + h * f(t, y)


def heun(f, t, y, h):
    k1 = f(t, y)
    k2 = f(t + h, y + h * k1)
    return y + h / 2 * (k1 + k2)


def midpoint(f, t, y, h):
    return y + h * f(t + h / 2, y + h / 2 * f(t, y))


def rk4(f, t, y, h):
    k1 = f(t, y)
    k2 = f(t + h / 2, y + h / 2 * k1)
    k3 = f(t + h / 2, y + h / 2 * k2)
    k4 = f(t + h, y + h * k3)
    return y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)


def explicit(A, b, c):
    """The step of the explicit Runge-Kutta method with the tableau (A, b, c)."""
    def step(f, t, y, h):
        k = []
        for i in range(len(b)):
            yi = y + h * sum((A[i][j] * k[j] for j in range(i)), np.zeros_like(y))
            k.append(f(t + c[i] * h, yi))
        return y + h * sum(b[i] * k[i] for i in range(len(b)))
    return step


HEUN3 = ([[0, 0, 0], [1 / 3, 0, 0], [0, 2 / 3, 0]], [1 / 4, 0, 3 / 4], [0, 1 / 3, 2 / 3])
RALSTON = ([[0, 0], [2 / 3, 0]], [1 / 4, 3 / 4], [0, 2 / 3])


def solve(step, f, t0, y0, h, n):
    """n steps of size h from (t0, y0); returns the array of y_0, ..., y_n."""
    ys = [np.array(y0, dtype=float)]
    for k in range(n):
        ys.append(step(f, t0 + k * h, ys[k], h))
    return np.array(ys)


def newton(f, jac, t, y, g, h, theta):
    """Solve z = y + h theta f(t + h, z) + g by Newton's method from z = y; returns z and the iterations."""
    z = np.array(y, dtype=float)
    n = len(z)
    for it in range(1, 21):
        r = -(z - y - h * theta * f(t + h, z) - g)
        d = np.linalg.solve(np.eye(n) - h * theta * jac(t + h, z), r)
        z = z + d
        if np.max(np.abs(d)) <= 1e-14 * (1 + np.max(np.abs(z))):
            return z, it
    return z, 20


def implicit_euler(jac):
    def step(f, t, y, h):
        return newton(f, jac, t, y, np.zeros_like(y), h, 1.0)[0]
    return step


def trapezoid(jac):
    def step(f, t, y, h):
        return newton(f, jac, t, y, h / 2 * f(t, y), h, 0.5)[0]
    return step


DP_C = [0, 1 / 5, 3 / 10, 4 / 5, 8 / 9, 1, 1]
DP_A = [[], [1 / 5], [3 / 40, 9 / 40], [44 / 45, -56 / 15, 32 / 9],
        [19372 / 6561, -25360 / 2187, 64448 / 6561, -212 / 729],
        [9017 / 3168, -355 / 33, 46732 / 5247, 49 / 176, -5103 / 18656],
        [35 / 384, 0, 500 / 1113, 125 / 192, -2187 / 6784, 11 / 84]]
DP_B5 = [35 / 384, 0, 500 / 1113, 125 / 192, -2187 / 6784, 11 / 84, 0]
DP_B4 = [5179 / 57600, 0, 7571 / 16695, 393 / 640, -92097 / 339200, 187 / 2100, 1 / 40]


def dopri(f, t0, t1, y0, tol, h0):
    """The Dormand-Prince pair 5(4) with step size control, as DoPri in Go. Returns the accepted points, the
    values, the number of evaluations of f, the number of rejected steps and the list of rejected (t, h)."""
    fac, facmin, facmax = 0.9, 0.2, 5.0
    t, y, h = t0, np.array(y0, dtype=float), h0
    ts, ys, rej = [t], [y], []
    k = [None] * 7
    k[0] = f(t, y)
    evals = 1
    n = len(y)
    while t < t1:
        if t + h > t1:
            h = t1 - t
        for i in range(1, 7):
            yi = y.copy()
            for j in range(i):
                yi = yi + h * DP_A[i][j] * k[j]
            k[i] = f(t + DP_C[i] * h, yi)
            z = yi
        evals += 6
        e = h * sum((DP_B5[j] - DP_B4[j]) * k[j] for j in range(7))
        sc = tol * (1 + np.maximum(np.abs(y), np.abs(z)))
        err = math.sqrt(float(np.sum((e / sc) ** 2)) / n)
        hnew = h * min(facmax, max(facmin, fac * (1 / err) ** 0.2)) if err > 0 else h * facmax
        if err <= 1:
            t, y = t + h, z
            ts.append(t)
            ys.append(z)
            k[0] = k[6]
        else:
            rej.append((t, h))
            hnew = min(hnew, h)
        h = hnew
    return np.array(ts), np.array(ys), evals, rej


MU = 0.012277471
ARENSTORF_T = 17.0652165601579625588917206249
ARENSTORF_Y0 = np.array([0.994, 0.0, 0.0, -2.00158510637908252240537862224])


def arenstorf(t, y):
    mu, nu = MU, 1 - MU
    d1 = ((y[0] + mu) ** 2 + y[1] ** 2) ** 1.5
    d2 = ((y[0] - nu) ** 2 + y[1] ** 2) ** 1.5
    return np.array([y[2], y[3],
                     y[0] + 2 * y[3] - nu * (y[0] + mu) / d1 - mu * (y[0] - nu) / d2,
                     y[1] - 2 * y[2] - nu * y[1] / d1 - mu * y[1] / d2])


def fcos(t, y):
    """y' = y cos t, with the solution exp(sin t) for y(0) = 1."""
    return y * math.cos(t)


def jcos(t, y):
    return np.array([[math.cos(t)]])


def osc(t, y):
    """The harmonic oscillator y1' = y2, y2' = -y1."""
    return np.array([y[1], -y[0]])


def josc(t, y):
    return np.array([[0.0, 1.0], [-1.0, 0.0]])


def symplectic_euler(force, q, p, h):
    p1 = p + h * force(q)
    return q + h * p1, p1
