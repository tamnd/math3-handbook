"""Shared by the pictures of G12, Chapter 8: circles on a sphere, and the plane of the angles of SU(3)."""

import itertools
import math

import numpy as np

T = np.linspace(0, 2 * math.pi, 181)
P1 = np.array([1.0, -1.0, 0.0]) / math.sqrt(2)
P2 = np.array([1.0, 1.0, -2.0]) / math.sqrt(6)
assert np.allclose([P1 @ P1, P2 @ P2, P1 @ P2, P1.sum(), P2.sum()], [1, 1, 0, 0, 0])
PERM = [list(p) for p in itertools.permutations(range(3))]


def flat(v):
    """Points of the plane theta_1 + theta_2 + theta_3 = 0 in orthonormal coordinates."""
    v = np.asarray(v, float)
    assert np.allclose(v.sum(axis=-1), 0)
    return np.stack([v @ P1, v @ P2], axis=-1)


def runs(eye, pts):
    """The pieces of a curve on the sphere: pairs (in front, points)."""
    front = pts @ eye.eye >= -1e-9
    out, i = [], 0
    for j in range(1, len(pts) + 1):
        if j == len(pts) or front[j] != front[i]:
            out.append((bool(front[i]), pts[max(i - 1, 0):j]))
            i = j
    return [(f, p) for f, p in out if len(p) > 1]


def loop(center, a, b):
    """The circle center + cos t a + sin t b."""
    return np.asarray(center, float) + np.outer(np.cos(T), a) + np.outer(np.sin(T), b)


def draw(c, eye, pts, color="muted", width=0.5, back=0.4, only=None, o=(0.0, 0.0)):
    """A curve on a sphere: a line in front, dashes behind."""
    o = np.asarray(o, float)
    for f, p in runs(eye, pts):
        if only is None or only == f:
            c.path(o + eye.page(p), color=color, width=width if f else back, dash="solid" if f else "dashed")
