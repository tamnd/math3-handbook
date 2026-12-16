"""Helpers for the figures of G3, Chapter 11 (minimal surfaces)."""

import numpy as np


def mean_curvature(x, u, v, h=1e-4):
    """The mean curvature (eG - 2fF + gE) / (2(EG - F^2)) of the chart x at (u, v), for the normal of x_u x x_v, with
    all derivatives by central differences of step h."""
    p = [[np.asarray(x(u + a * h, v + b * h), float) for b in (-1, 0, 1)] for a in (-1, 0, 1)]
    xu, xv = (p[2][1] - p[0][1]) / (2 * h), (p[1][2] - p[1][0]) / (2 * h)
    xuu, xvv = (p[2][1] - 2 * p[1][1] + p[0][1]) / h ** 2, (p[1][2] - 2 * p[1][1] + p[1][0]) / h ** 2
    xuv = (p[2][2] - p[2][0] - p[0][2] + p[0][0]) / (4 * h * h)
    n = np.cross(xu, xv)
    n = n / np.linalg.norm(n)
    E, F, G = xu @ xu, xu @ xv, xv @ xv
    e, f, g = xuu @ n, xuv @ n, xvv @ n
    return float((e * G - 2 * f * F + g * E) / (2 * (E * G - F * F)))


def relax_minimal(h, d, sweeps, tol=0.0, log=None):
    """The relaxation of alg:msf-relax, as Relax in examples/G3/minimal: Gauss-Seidel sweeps over the inner points of
    the grid h (a list of lists, changed in place) for the minimal surface equation with the step d. It stops after
    the given number of sweeps or when the largest change of a sweep is below tol, and returns the list of the largest
    changes. If log is a function, it is called with h after each sweep."""
    n = len(h) - 1
    changes = []
    for _ in range(sweeps):
        worst = 0.0
        for i in range(1, n):
            hm, h0, hp = h[i - 1], h[i], h[i + 1]
            for j in range(1, n):
                p = (hp[j] - hm[j]) / (2 * d)
                q = (h0[j + 1] - h0[j - 1]) / (2 * d)
                pq = (hp[j + 1] - hp[j - 1] - hm[j + 1] + hm[j - 1]) / 4
                a, c = 1 + q * q, 1 + p * p
                nxt = (a * (hp[j] + hm[j]) + c * (h0[j + 1] + h0[j - 1]) - 2 * p * q * pq) / (2 * (a + c))
                worst = max(worst, abs(nxt - h0[j]))
                h0[j] = nxt
        changes.append(worst)
        if log is not None:
            log(h)
        if worst < tol:
            break
    return changes
