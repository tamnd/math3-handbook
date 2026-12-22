"""Shared computing for the figures of C8, Chapter 6 (no figure here).

Rotations: rot(k, a) = R(e_k, a), euler_rotation = eq:rigb-euler-angles, expm = Rodrigues' formula. Free body: the
field of Euler's equations in principal axes and free(I, w0, R0, h, n), which moves Omega and R by alg:rigb-lie-step.
Drawing: box_faces, the faces of a box that the eye sees, and visible_runs, which cuts a curve on a convex surface into
the parts in front and behind. The surfaces come from lagmkit (Chapter 2).
"""

import math

import numpy as np
from lagmkit import Scene, grid, rk4, rk4_step, sphere  # noqa: F401

DEG = math.pi / 180


def hat(w):
    """The skew matrix with hat(w) x = w x x."""
    return np.array([[0, -w[2], w[1]], [w[2], 0, -w[0]], [-w[1], w[0], 0]], float)


def expm(w):
    """The rotation e^{hat w} by Rodrigues' formula."""
    t = float(np.linalg.norm(w))
    a, b = (1.0, 0.5) if t < 1e-12 else (math.sin(t) / t, 2 * math.sin(t / 2) ** 2 / t ** 2)
    W = hat(w)
    return np.eye(3) + a * W + b * W @ W


def rot(k, a):
    """The rotation by the angle a about the axis e_k, k = 1, 2, 3."""
    return expm(a * np.eye(3)[k - 1])


def euler_rotation(phi, theta, psi):
    return rot(3, phi) @ rot(1, theta) @ rot(3, psi)


def euler_field(I):
    """The right side of Euler's equations for Omega."""
    I = np.asarray(I, float)
    return lambda w: np.cross(I * w, w) / I


def free(I, w0, R0, h, n):
    """n steps of the free body from (w0, R0): the arrays of Omega and R at the times 0, h, ..., n h."""
    f = euler_field(I)
    w, R = np.asarray(w0, float), np.asarray(R0, float)
    ws, Rs = [w], [R]
    for _ in range(n):
        mid = rk4_step(f, w, h / 2)
        R = R @ expm(h * mid)
        w = rk4_step(f, mid, h / 2)
        ws.append(w)
        Rs.append(R)
    return np.array(ws), np.array(Rs)


def to_vertical(v, up=(0.0, 0.0, 1.0)):
    """The rotation of least angle that takes the direction of v to up."""
    a, b = np.asarray(v, float) / np.linalg.norm(v), np.asarray(up, float)
    n = np.cross(a, b)
    s = np.linalg.norm(n)
    return np.eye(3) if s < 1e-12 else expm(math.atan2(s, a @ b) * n / s)


def flip_time(I, w):
    """T_f of eq:rigb-flip-time for a start w, with K from the arithmetic-geometric mean."""
    I1, I2, I3 = I
    e2 = I1 * w[0] ** 2 + I2 * w[1] ** 2 + I3 * w[2] ** 2
    m2 = (I1 * w[0]) ** 2 + (I2 * w[1]) ** 2 + (I3 * w[2]) ** 2
    A = math.sqrt((e2 * I3 - m2) / (I2 * (I3 - I2)))
    B = math.sqrt((m2 - e2 * I1) / (I2 * (I2 - I1)))
    a, b = min(A, B), max(A, B)
    sigma = math.sqrt((I3 - I2) * (I2 - I1) / (I1 * I3))
    x, y = 1.0, math.sqrt(1 - (a / b) ** 2)
    for _ in range(40):
        x, y = (x + y) / 2, math.sqrt(x * y)
    return 2 / (sigma * b) * math.pi / (2 * x)


def box_faces(center, R, sides, eye):
    """The faces (four corners, outer normal) of the box with the given sides at the position R that the eye sees."""
    c, h = np.asarray(center, float), np.asarray(sides, float) / 2
    out = []
    for k in range(3):
        i, j = (k + 1) % 3, (k + 2) % 3
        for s in (1, -1):
            n = s * R[:, k]
            if n @ eye > 1e-9:
                q = [c + R @ (s * h[k] * np.eye(3)[k] + a * h[i] * np.eye(3)[i] + b * h[j] * np.eye(3)[j])
                     for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
                out.append((q, n))
    return out


def visible_runs(pts, front):
    """The pieces of the polyline pts as pairs (piece, seen), where front(p) tells whether the eye sees p."""
    pts = [np.asarray(p, float) for p in pts]
    seen = [bool(front(p)) for p in pts]
    out, i = [], 0
    while i < len(pts) - 1:
        j = i
        while j < len(pts) - 1 and seen[j] == seen[i]:
            j += 1
        out.append((pts[i:j + 1], seen[i]))
        i = j
    return out
