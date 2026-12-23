"""Helpers for the figures of G8, Chapter 8 (chad): the unit disc model of the hyperbolic plane.

A point is a complex number z with |z| < 1, and tanh(d(0, z)/2) = |z|. The geodesic through two points lies on a circle
that meets the rim at right angles. Its centre m solves 2 Re(m conj(z)) = 1 + |z|^2 for both points. The isometries are
z -> e^{it} (z + a)/(1 + conj(a) z).
"""

import cmath
import math

import numpy as np

TAU = 2 * math.pi


def at(r, deg):
    """The point at distance r from 0 in the direction deg (degrees)."""
    return cmath.rect(math.tanh(r / 2), math.radians(deg))


def dist(z, w):
    return 2 * math.atanh(abs((z - w) / (1 - z.conjugate() * w)))


def move(a, z):
    """The isometry along the diameter through a that takes 0 to a."""
    return (z + a) / (1 + a.conjugate() * z)


def along(z, w, t):
    """The point at the fraction t of the geodesic from z to w."""
    u = move(-z, w)
    if abs(u) < 1e-15:
        return z
    return move(z, u / abs(u) * math.tanh(t * math.atanh(abs(u))))


def circle(z, w):
    """The centre and the radius of the circle of the geodesic through z and w, or None for a diameter."""
    D = 2 * (z.real * w.imag - z.imag * w.real)
    if abs(D) < 1e-9:
        return None
    a, b = 1 + abs(z) ** 2, 1 + abs(w) ** 2
    m = complex((a * w.imag - b * z.imag) / D, (b * z.real - a * w.real) / D)
    r = abs(z - m)
    assert abs(abs(m) ** 2 - 1 - r * r) < 1e-6 * r * r, "the circle does not meet the rim at right angles"
    return m, r


def arc(z, w, n=60):
    """n + 1 points of the geodesic between z and w (points of the disc or of the rim)."""
    c = circle(z, w)
    if c is None:
        return [z + (w - z) * k / n for k in range(n + 1)]
    m, r = c
    a = cmath.phase(z - m)
    d = cmath.phase((w - m) / (z - m))
    return [m + cmath.rect(r, a + d * k / n) for k in range(n + 1)]


def ends(z, w):
    """The two points of the rim on the geodesic through z and w: first the end behind z, then the end beyond w."""
    u = move(-z, w)
    u /= abs(u)
    return move(z, -u), move(z, u)


def ball(c, r, n=120):
    """The circle of the points at distance r from c."""
    return [move(c, cmath.rect(math.tanh(r / 2), TAU * k / n)) for k in range(n)]


def xy(zs):
    return [(z.real, z.imag) for z in zs]


class Disc:
    """The disc on a panel, in units of its radius."""

    def __init__(self, ax, rim=True):
        self.ax = ax
        ax.camera = None
        if rim:
            ax.circle((0, 0), 1, color="muted", width=0.7)

    def seg(self, z, w, **style):
        self.ax.path(xy(arc(z, w)), **{"width": 1.1, **style})

    def line(self, z, w, **style):
        self.seg(*ends(z, w), **style)

    def path(self, zs, **style):
        self.ax.path(xy(zs), **style)

    def dot(self, z, label=None, pos="right", r=1.5, **style):
        self.ax.point((z.real, z.imag), label, pos=pos, r=r, **style)

    def label(self, z, text, pos="right", gap=3, **style):
        self.ax.label((z.real, z.imag), text, pos=pos, gap=gap, **{"size": "footnotesize", **style})


# The regular octagon with the angle pi/4 at each vertex, with opposite sides glued: a surface of genus 2.
R8 = math.acosh(1 / math.tan(math.pi / 8) ** 2)
IN8 = math.acosh(1 / math.tan(math.pi / 8))
OCT = [at(R8, 45 * k + 22.5) for k in range(8)]
SIDE = [at(2 * IN8, 45 * k) for k in range(8)]  # the image of 0 under the side pairing a_k; a_{k+4} is the inverse


def glue(k, z):
    """The side pairing a_k: the translation by 2 IN8 along the diameter in the direction 45 k degrees."""
    return move(SIDE[k % 8], z)


def _check():
    p, q = OCT[0], OCT[1]
    c = move(-p, q), move(-p, OCT[7])
    assert abs(abs(cmath.phase(c[0] / c[1])) - math.pi / 4) < 1e-9
    assert abs(glue(0, OCT[4]) - OCT[7]) < 1e-9 and abs(glue(0, OCT[3]) - OCT[0]) < 1e-9


_check()
