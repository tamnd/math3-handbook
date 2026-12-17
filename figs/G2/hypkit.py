"""Shared geometry for the figures of G2, Chapter 11 (no figure here): generalized circles, inversion, the geodesics
of the Poincaré disc and of the upper half-plane, and the maps between the hyperboloid, the disc and the half-plane.

A generalized circle is a triple (A, B, C) with A and C real and B complex: the points z with
A|z|^2 + conj(B) z + B conj(z) + C = 0. The formulas are those of Sections 11.1 to 11.4, so a drawing cannot disagree
with the text. Each function works with Python complex numbers.
"""

import cmath
import math

import numpy as np


def triple(a, r):
    """The generalized circle with the centre a and the radius r."""
    return (1.0, -complex(a), abs(a) ** 2 - r * r)


def value(g, z):
    """A|z|^2 + 2 Re(conj(B) z) + C, which is zero exactly on g."""
    A, B, C = g
    return A * abs(z) ** 2 + 2 * (B.conjugate() * z).real + C


def invert(g, z):
    """The inversion in g (the reflection when g is a line): z -> -(B conj(z) + C)/(A conj(z) + conj(B))."""
    A, B, C = g
    zc = complex(z).conjugate()
    return -(B * zc + C) / (A * zc + B.conjugate())


def centre_radius(g):
    """The centre and the radius of a generalized circle with A != 0."""
    A, B, C = g
    return -B / A, math.sqrt(abs(B) ** 2 - A * C) / abs(A)


def lift(z):
    """The vector (1 + |z|^2, 2 Re z, 2 Im z): a line A = C of the disc passes through z when (A, Re B, Im B) is
    orthogonal to it."""
    return np.array([1 + abs(z) ** 2, 2 * z.real, 2 * z.imag])


def geodesic(z, w):
    """The line of the disc through the distinct points z and w, as a triple with A = C."""
    c = np.cross(lift(complex(z)), lift(complex(w)))
    return (float(c[0]), complex(c[1], c[2]), float(c[0]))


def dist_disc(z, w):
    """The distance in the disc: sinh(d/2)^2 = |z - w|^2 / ((1 - |z|^2)(1 - |w|^2))."""
    return 2 * math.asinh(abs(z - w) / math.sqrt((1 - abs(z) ** 2) * (1 - abs(w) ** 2)))


def dist_half(z, w):
    """The distance in the half-plane: cosh d = 1 + |z - w|^2 / (2 Im z Im w)."""
    return 2 * math.asinh(abs(z - w) / (2 * math.sqrt(z.imag * w.imag)))


def to_half(z):
    """The Cayley map from the disc to the half-plane."""
    return 1j * (1 + z) / (1 - z)


def to_disc(w):
    """The inverse of the Cayley map."""
    return (w - 1j) / (w + 1j)


def from_hyperboloid(x):
    """The projection of a point of the hyperboloid from (0, 0, -1) to the disc."""
    return complex(x[0], x[1]) / (1 + x[2])


def to_hyperboloid(z):
    """The inverse of the projection: (2 Re z, 2 Im z, 1 + |z|^2) / (1 - |z|^2)."""
    d = 1 - abs(z) ** 2
    return np.array([2 * z.real / d, 2 * z.imag / d, (1 + abs(z) ** 2) / d])


def _short_arc(c, r, z, w, n):
    a0, a1 = cmath.phase(z - c), cmath.phase(w - c)
    da = (a1 - a0 + math.pi) % (2 * math.pi) - math.pi  # the shorter way round
    return [c + r * cmath.exp(1j * (a0 + da * t)) for t in np.linspace(0, 1, n)]


def disc_arc(z, w, n=60):
    """Points of the geodesic segment from z to w in the disc. The ends may lie on the unit circle (ideal points),
    since the lift and the cross product work there too."""
    z, w = complex(z), complex(w)
    A, B, C = geodesic(z, w)
    if abs(A) < 1e-12 * abs(B):  # a diameter
        return [z + (w - z) * t for t in np.linspace(0, 1, n)]
    c, r = centre_radius((A, B, C))
    return _short_arc(c, r, z, w, n)


def disc_line(z, w, n=120):
    """The whole line of the disc through the points z and w, from end to end."""
    g = geodesic(z, w)
    A, B, C = g
    if abs(A) < 1e-12 * abs(B):  # a diameter, normal B
        u = 1j * B / abs(B)
        return [u * t for t in np.linspace(-1, 1, n)]
    c, r = centre_radius(g)
    # the ends: the points of the circle at the distance 1 from 0 and r from c
    phi = math.atan2(r, 1.0)  # angle at 0 between c and an end, since |c|^2 = 1 + r^2
    e1, e2 = cmath.exp(1j * (cmath.phase(c) - phi)), cmath.exp(1j * (cmath.phase(c) + phi))
    return _short_arc(c, r, e1, e2, n)


def half_arc(z, w, n=60):
    """Points of the geodesic segment from z to w in the upper half-plane (w may be real, not infinity)."""
    z, w = complex(z), complex(w)
    if abs(z.real - w.real) < 1e-12:
        return [z + (w - z) * t for t in np.linspace(0, 1, n)]
    # the centre x on the real axis with |z - x| = |w - x|
    x = (abs(w) ** 2 - abs(z) ** 2) / (2 * (w.real - z.real))
    r = abs(z - x)
    a0, a1 = cmath.phase(z - x), cmath.phase(w - x)
    return [x + r * cmath.exp(1j * (a0 + (a1 - a0) * t)) for t in np.linspace(0, 1, n)]


def xy(pts):
    """Complex points as (x, y) pairs for the canvas."""
    return [(p.real, p.imag) for p in pts]


def tiling(p, q, depth):
    """The tiles of the regular tiling {p, q} of the disc to the given depth, built as in Section 11.7: the first tile
    has its centre at 0 and its vertices at the radius tanh(R/2) with cosh R = cot(pi/p) cot(pi/q), and a tile of
    depth k + 1 is the reflection of a tile of depth k in one of its sides. Returns the tiles as (vertices, centre,
    depth) and the counts of the tiles of depth at most k."""
    R = math.acosh(1 / (math.tan(math.pi / p) * math.tan(math.pi / q)))
    rho = math.tanh(R / 2)
    first = ([rho * cmath.exp(2j * math.pi * k / p) for k in range(p)], 0j, 0)
    tiles, front, counts = [first], [first], [1]
    for d in range(depth):
        nxt = []
        for vs, c, _ in front:
            for k in range(p):
                g = geodesic(vs[k], vs[(k + 1) % p])
                nc = invert(g, c)
                if any(dist_disc(nc, t[1]) < 1e-6 for t in tiles):
                    continue
                t = ([invert(g, v) for v in vs], nc, d + 1)
                tiles.append(t)
                nxt.append(t)
        front = nxt
        counts.append(len(tiles))
    return tiles, counts
