"""Helpers for the figures of S12 Chapter 5, congruent shapes. It has no @figure, so it draws nothing by itself, and
its name does not start with _, so a change here draws again only the figures that import it.

    P                           a point as a numpy array
    dist, polar, angle_at       the length of a segment, a point at a distance in a direction, the size of an angle
    turn, flip                  the turn of a point about a centre, the flip of a point in the line through two points
    cross, cr                   the crossing of two lines, each given by two points; the cross product of two vectors
    mid, foot                   the midpoint of a segment; the foot of the perpendicular from a point to a line
    draw_tri                    a polygon filled with a light tint, with an outline in ink or dashed
    mark_angle                  the mark of the angle less than 180 degrees at a corner, with one, two or three arcs

Look: shapes in ink with a light tint of the accent, moved copies dashed, helper lines muted and dashed, equal
sides with the same number of strokes, equal angles with the same arc.
"""

from __future__ import annotations

import math

import numpy as np

from mhb.figlib import tint

FILL = tint("accent", 0.85)
PALE = tint("accent", 0.93)


def P(x: float, y: float) -> np.ndarray:
    return np.array([float(x), float(y)])


def dist(p, q) -> float:
    return float(np.hypot(*(np.asarray(q, float) - np.asarray(p, float))))


def polar(c, r: float, deg: float) -> np.ndarray:
    """The point at the distance r from c in the direction deg degrees, counterclockwise from east."""
    t = math.radians(deg)
    return np.asarray(c, float) + r * np.array([math.cos(t), math.sin(t)])


def angle_at(v, a, b) -> float:
    """The size of the angle at v between the rays toward a and b, in degrees, from 0 to 180."""
    u = np.asarray(a, float) - np.asarray(v, float)
    w = np.asarray(b, float) - np.asarray(v, float)
    c = float(np.dot(u, w) / (np.linalg.norm(u) * np.linalg.norm(w)))
    return math.degrees(math.acos(max(-1.0, min(1.0, c))))


def turn(p, c, deg: float) -> np.ndarray:
    """The image of p under the turn about c through deg degrees, counterclockwise."""
    t = math.radians(deg)
    m = np.array([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]])
    return np.asarray(c, float) + m @ (np.asarray(p, float) - np.asarray(c, float))


def flip(p, a, b) -> np.ndarray:
    """The image of p under the flip in the line through a and b."""
    return 2 * foot(p, a, b) - np.asarray(p, float)


def foot(p, a, b) -> np.ndarray:
    """The foot of the perpendicular from p to the line through a and b."""
    a = np.asarray(a, float)
    d = np.asarray(b, float) - a
    return a + d * float(np.dot(np.asarray(p, float) - a, d) / np.dot(d, d))


def cr(u, w) -> float:
    """The cross product of two plane vectors: positive when w is counterclockwise from u."""
    return float(u[0] * w[1] - u[1] * w[0])


def mid(p, q) -> np.ndarray:
    return (np.asarray(p, float) + np.asarray(q, float)) / 2


def cross(a, b, c, d) -> np.ndarray:
    """The point where the line through a and b meets the line through c and d."""
    a, b, c, d = (np.asarray(x, float) for x in (a, b, c, d))
    r, s = b - a, d - c
    t = cr(c - a, s) / cr(r, s)
    return a + t * r


def draw_tri(ax, pts, fill=FILL, dash: str = "solid", color: str = "ink"):
    """A polygon with a light fill and an outline; dash="dashed" for a moved copy."""
    ax.polygon([tuple(p) for p in pts], fill=fill, color=color, dash=dash)


def mark_angle(ax, v, a, b, n: int = 1, label: str | None = None, r: float = 10.0):
    """The mark of the angle at v between the rays toward a and b, the one less than 180 degrees, with n arcs."""
    u = np.asarray(a, float) - np.asarray(v, float)
    w = np.asarray(b, float) - np.asarray(v, float)
    if cr(u, w) < 0:
        a, b = b, a
    for k in range(n):
        ax.angle(v, a, b, label=label if k == n - 1 else None, r=r + 3.0 * k)
