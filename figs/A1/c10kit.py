"""Shared drawing for the figures of A1, Chapters 10 and 11 (no figure here): right-angle marks in space and in the
plane, and the plane spanned by two vectors as a patch round a point.

Every mark is computed from the vectors it marks, so a drawing cannot put a right angle where the numbers have none.
"""

import numpy as np

from mhb.figlib import style


def unit(v):
    v = np.asarray(v, float)
    return v / np.linalg.norm(v)


def right_angle3(c, at, d1, d2, s: float = 0.18, color: str = "ink"):
    """The square mark of a right angle at the point `at` in space between the directions d1 and d2, side s. The
    program checks that d1 and d2 are orthogonal."""
    d1, d2 = unit(d1), unit(d2)
    assert abs(d1 @ d2) < 1e-9, "right_angle3: the directions are not orthogonal"
    at = np.asarray(at, float)
    a, b, m = at + s * d1, at + s * d2, at + s * (d1 + d2)
    c.segment3(a, m, color=color, width=style.CTRL)
    c.segment3(m, b, color=color, width=style.CTRL)


def right_angle2(c, at, d1, d2, s: float = 0.16, color: str = "ink"):
    """The same mark in the plane, from computed directions."""
    d1, d2 = unit(d1), unit(d2)
    assert abs(d1 @ d2) < 1e-9, "right_angle2: the directions are not orthogonal"
    at = np.asarray(at, float)
    c.polyline([at + s * d1, at + s * (d1 + d2), at + s * d2], color=color, width=style.CTRL)


def patch(u, v, center, half=(1.0, 1.0)):
    """The parallelogram center +- half[0] u' +- half[1] v', where u', v' are an orthonormal basis of the plane
    spanned by u and v, with u' along u."""
    e1 = unit(u)
    w = np.asarray(v, float) - (np.asarray(v, float) @ e1) * e1
    e2 = unit(w)
    c0 = np.asarray(center, float)
    h1, h2 = half
    return [c0 - h1 * e1 - h2 * e2, c0 + h1 * e1 - h2 * e2, c0 + h1 * e1 + h2 * e2, c0 - h1 * e1 + h2 * e2]


def frame(u, v):
    """The map x -> (x . f1, x . f2, x . f3) with f1, f2 an orthonormal basis of the plane of u and v (f1 along u)
    and f3 = f1 x f2. It is a rotation, so it keeps lengths and angles, and it lays the plane flat on the floor of
    the picture, where a camera sees it at a slant."""
    f1 = unit(u)
    f2 = unit(np.asarray(v, float) - (np.asarray(v, float) @ f1) * f1)
    f3 = np.cross(f1, f2)
    M = np.array([f1, f2, f3])
    return lambda x: M @ np.asarray(x, float)
