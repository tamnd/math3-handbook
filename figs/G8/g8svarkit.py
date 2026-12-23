"""Helpers for the figures of G8, Chapter 7 (svar): curves on convex surfaces, and geodesics of an ellipsoid.

A point of a convex surface is seen from far away exactly if the outer normal there makes an acute angle with the direction to
the eye. draw_curve draws the seen parts of a curve in full and the hidden parts thin and dashed.
"""

import numpy as np


def simpson(f, a, b, n=2000):
    """The integral of f over [a, b] by the rule of Simpson with n steps."""
    t = np.linspace(a, b, n + 1)
    w = np.ones(n + 1)
    w[1:-1:2], w[2:-1:2] = 4, 2
    return float((b - a) / n / 3 * (w * np.array([f(x) for x in t])).sum())


def pieces(pts, front):
    """The curve pts, cut into pieces (seen, points) by the signs of the numbers front at the middle of each step."""
    out = []
    for p, q, s in zip(pts[:-1], pts[1:], front):
        seen = bool(s > 0)
        if out and out[-1][0] == seen:
            out[-1][1].append(q)
        else:
            out.append((seen, [p, q]))
    return out


def draw_curve(ax, pts, eye, w=(1.0, 1.0, 1.0), hidden=True, color="accent", width=1.3, dash="solid", back="muted"):
    """The curve pts on the ellipsoid sum of w_i x_i^2 = 1."""
    pts = np.asarray(pts, float)
    mid = (pts[:-1] + pts[1:]) / 2
    for seen, q in pieces(pts, (mid * np.array(w)) @ np.asarray(eye, float)):
        if seen:
            ax.path(q, color=color, width=width, dash=dash)
        elif hidden:
            ax.path(q, color=back, width=0.5, dash="dashed")


def flow(axes, p, dirs, times, h):
    """The geodesics of unit speed from p with the initial velocities dirs, and the solutions f of f'' + Kf = 0 with f(0) = 0 and
    f'(0) = 1, at the times h k, k = 0, ..., times: an array of the shape (times + 1, len(dirs), 8) with rows (c, c', f, f')."""
    W = 1 / np.array(axes, float) ** 2

    def rate(y):
        x, v, f, g = y[:, :3], y[:, 3:6], y[:, 6], y[:, 7]
        m = W * x
        mm = (m * m).sum(axis=1)
        acc = -((W * v * v).sum(axis=1) / mm)[:, None] * m
        return np.hstack([v, acc, g[:, None], (-W.prod() / mm ** 2 * f)[:, None]])

    n = len(dirs)
    y = np.hstack([np.tile(p, (n, 1)), np.asarray(dirs, float), np.zeros((n, 1)), np.ones((n, 1))])
    out = [y]
    for _ in range(times):
        k1 = rate(y)
        k2 = rate(y + h / 2 * k1)
        k3 = rate(y + h / 2 * k2)
        k4 = rate(y + h * k3)
        y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        out.append(y)
    return np.array(out)
