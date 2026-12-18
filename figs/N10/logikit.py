"""Shared computing for the figures of N10, Chapter 7 (no figure here): the attractor of the logistic family seen
from the orbit of 1/2, its period, the bifurcation diagram as runs of marked cells, and the superstable parameters.

These follow alg:logi-diagram and alg:logi-superstable of the Go package examples/N10/logistic, in floating point.
"""

import math

from mhb.figlib import tint

MU_INF = 3.5699456718709449    # the limit of the cascade


def f(mu, x):
    return mu * x * (1 - x)


def attractor(mu, transient=1000, keep=250):
    """keep points of the orbit of 1/2 after transient steps."""
    x = 0.5
    for _ in range(transient):
        x = f(mu, x)
    out = []
    for _ in range(keep):
        x = f(mu, x)
        out.append(x)
    return out


def period(mu, tol=1e-7, maxp=64):
    """The least p <= maxp with x_{k+p} = x_k (to tol) on the attractor, or 0 when there is none."""
    xs = attractor(mu, 4000, 2 * maxp)
    for p in range(1, maxp + 1):
        if all(abs(xs[k + p] - xs[k]) < tol for k in range(maxp)):
            return p
    return 0


LEVELS = (0.0, 0.45, 0.75)     # the share of white in the cells of high, middle and low density


def diagram(m0, m1, y0, y1, nx, ny, transient=1000, keep=1200, flip=False, cuts=(3.0, 1.0)):
    """The bifurcation diagram on [m0, m1] x [y0, y1] as a grid of nx columns and ny rows: for each column the runs
    (j0, j1, level) of rows that the attractor marks, where level 0, 1 or 2 says whether the cell got more than
    cuts[0], more than cuts[1] or fewer times the mean share keep / ny of the points, averaged over three rows. flip reads x upside down,
    as 1 - x."""
    mean = keep / ny
    cols = []
    for i in range(nx):
        mu = m0 + (m1 - m0) * (i + 0.5) / nx
        hits = {}
        for x in attractor(mu, transient, keep):
            y = 1 - x if flip else x
            if y0 <= y < y1:
                j = int((y - y0) / (y1 - y0) * ny)
                hits[j] = hits.get(j, 0) + 1
        runs = []
        for j in sorted(hits):
            n = (hits.get(j - 1, 0) + hits[j] + hits.get(j + 1, 0)) / 3     # smoothed over three rows
            lev = 0 if n > cuts[0] * mean else 1 if n > cuts[1] * mean else 2
            if runs and runs[-1][1] == j and runs[-1][2] == lev:
                runs[-1][1] = j + 1
            else:
                runs.append([j, j + 1, lev])
        cols.append(runs)
    return cols


def draw_diagram(c, cols, m0, m1, y0, y1, ny, sx=1.0, sy=1.0, color="accent", ox=0.0, oy=0.0):
    """Draw the runs of diagram() as filled cells, darker where the points are denser, at ox + sx mu across and
    oy + sy y up in the canvas. Each cell reaches a little into the next column so that no seam shows."""
    nx = len(cols)
    dx, dy = (m1 - m0) / nx, (y1 - y0) / ny
    for i, runs in enumerate(cols):
        xa, xb = ox + sx * (m0 + i * dx), ox + sx * (m0 + (i + 1.25) * dx)
        for j0, j1, lev in runs:
            ya, yb = oy + sy * (y0 + j0 * dy), oy + sy * (y0 + j1 * dy)
            c.path([(xa, ya), (xb, ya), (xb, yb), (xa, yb)], color=None, closed=True,
                   fill=tint(color, LEVELS[lev]))


def orbit_half(mu, m):
    """f^m(1/2) - 1/2 and its derivative in mu, by the chain rule along the orbit."""
    x, dx = 0.5, 0.0
    for _ in range(m):
        x, dx = mu * x * (1 - x), x * (1 - x) + mu * (1 - 2 * x) * dx
    return x - 0.5, dx


def newton(mu, m, steps=60):
    for _ in range(steps):
        g, dg = orbit_half(mu, m)
        step = g / dg
        mu -= step
        if abs(step) < 1e-15:
            break
    return mu


def superstable(k):
    """s_0, ..., s_k: s_n is the parameter where 1/2 lies on an attracting cycle of period 2^n.

    Newton starts from the last gap divided by a fixed ratio, 4 and then 4.6692, in place of the running delta.
    """
    s = [2.0, 1 + math.sqrt(5)]
    while len(s) <= k:
        n = len(s)
        guess = s[-1] + (s[-1] - s[-2]) / (4.6692 if n > 2 else 4.0)
        s.append(newton(guess, 2 ** n))
    return s[:k + 1]
