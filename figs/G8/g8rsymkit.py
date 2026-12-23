"""Helpers for the figures of G8, Chapter 11 (rsym): a small flag, and symmetric 2 x 2 matrices as ellipses.

A flag is a pole from (0, 0) to (0, h) with a triangle at its top, in coordinates of the plane. It has no symmetry, so
its image shows what a map does. Each edge has many points, so that the image under a curved map is curved too.
"""

import math

import numpy as np


def flag(h=0.55, w=0.42, n=8):
    """The pole and the closed triangle of the flag as two arrays of points."""
    def edge(p, q):
        return [np.array(p) + (np.array(q) - np.array(p)) * k / n for k in range(n)]
    top, tip, low = (0.0, h), (w, 0.76 * h), (0.0, 0.52 * h)
    return np.array(edge((0.0, 0.0), top) + [np.array(top)]), np.array(edge(top, tip) + edge(tip, low) + edge(low, top))


def rot(deg):
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return np.array([[c, -s], [s, c]])


def spd(a, b, deg):
    """The matrix A for which the ellipse of the points A^{1/2} u, |u| = 1, has the half axes a and b, and the axis a
    in the direction deg."""
    return rot(deg) @ np.diag([a * a, b * b]) @ rot(deg).T


def fun(A, f):
    """f(A) for a symmetric matrix A."""
    w, U = np.linalg.eigh(A)
    return (U * f(w)) @ U.T


def ellipse(A, centre=(0.0, 0.0), n=96):
    """n points A^{1/2} u + centre."""
    t = np.linspace(0, 2 * math.pi, n, endpoint=False)
    return (fun(A, np.sqrt) @ np.array([np.cos(t), np.sin(t)])).T + np.array(centre)
