"""Shared drawing for the figures of A1, Chapter 8 (no figure here): the matrix A of the chapter, its eigenvectors,
and the field of arrows x -> x + s A x on the unit circle.

Every image is computed here as M times a vector, so the drawing cannot disagree with the matrices in the text.
"""

import math

import numpy as np

from mhb.figlib import style

A = np.array([[4.0, 1.0], [2.0, 3.0]])
V1, V2 = np.array([1.0, 1.0]), np.array([1.0, -2.0])
assert np.allclose(A @ V1, 5 * V1) and np.allclose(A @ V2, 2 * V2)


def unit(v):
    v = np.asarray(v, float)
    return v / np.linalg.norm(v)


def field(c, M, n: int = 24, s: float = 0.2, extra=(), color="muted"):
    """At n points x of the unit circle (and at the points in `extra`) an arrow from x to x + s M x, with the circle
    in light grey. The points in `extra` and their arrows are drawn in the accent."""
    M = np.asarray(M, float)
    c.circle((0, 0), 1.0, color="light", width=style.GRID)
    for k in range(n):
        t = 2 * math.pi * k / n
        x = np.array([math.cos(t), math.sin(t)])
        c.arrow(x, x + s * (M @ x), color=color, width=style.CTRL)
        c.point(x, color="ink", r=1.0)
    for x in extra:
        x = unit(x)
        c.arrow(x, x + s * (M @ x), color="accent", width=style.VECTOR)
        c.point(x, color="accent", r=1.4)
