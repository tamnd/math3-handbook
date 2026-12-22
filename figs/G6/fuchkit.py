"""Shared geometry for the figures of G6, Chapter 10 (no figure here): automorphisms of the disc and of the half-plane as
matrices, geodesic segments of the disc, regular polygons with given angles, tilings by reflections, and the images of the
modular domain F.

A matrix is a tuple (a, b, c, d) and acts as z -> (az + b)/(cz + d). Each point is a Python complex number.
"""

import cmath
import math

ONE = (1, 0, 0, 1)
S, T = (0, -1, 1, 0), (1, 1, 0, 1)
RHO = cmath.exp(2j * math.pi / 3)


def act(m, z):
    return (m[0] * z + m[1]) / (m[2] * z + m[3])


def mul(m, n):
    return (m[0] * n[0] + m[1] * n[2], m[0] * n[1] + m[1] * n[3], m[2] * n[0] + m[3] * n[2], m[2] * n[1] + m[3] * n[3])


def inv(m):
    """The inverse of a matrix with the determinant 1."""
    return (m[3], -m[1], -m[2], m[0])


def power(m, k):
    r = ONE
    for _ in range(abs(k)):
        r = mul(r, m if k > 0 else inv(m))
    return r


def rotation(p, t):
    """The rotation of the disc by the angle t round p, with the determinant 1."""
    s = 1 / math.sqrt(1 - abs(p) ** 2)
    move = (s, p * s, p.conjugate() * s, s)
    turn = (cmath.exp(0.5j * t), 0, 0, cmath.exp(-0.5j * t))
    return mul(mul(move, turn), inv(move))


def moving(p, q, p1, q1):
    """The automorphism of the disc that moves p to p1 and q to q1. The two distances must agree."""
    def to0(p):
        s = 1 / math.sqrt(1 - abs(p) ** 2)
        return (s, -p * s, -p.conjugate() * s, s)
    t = cmath.phase(act(to0(p1), q1) / act(to0(p), q))
    m = mul(inv(to0(p1)), mul((cmath.exp(0.5j * t), 0, 0, cmath.exp(-0.5j * t)), to0(p)))
    assert abs(act(m, p) - p1) < 1e-9 and abs(act(m, q) - q1) < 1e-9
    return m


def dist(z, w):
    """The hyperbolic distance in the disc."""
    return 2 * math.atanh(abs(z - w) / abs(1 - z.conjugate() * w))


def middle(p, q):
    """The midpoint of the segment of the disc from p to q."""
    w = (q - p) / (1 - p.conjugate() * q)
    u = math.tanh(0.5 * math.atanh(abs(w))) * w / abs(w)
    return (u + p) / (1 + p.conjugate() * u)


def geo(p, q, tol=4e-4):
    """Points on the geodesic of the disc from p to q. The polygon through them is closer than tol to the arc."""
    w = (q - p) / (1 - p.conjugate() * q)
    half = cmath.phase((q - p) / w)
    if abs(half) < 1e-6:
        return [p, q]
    r = abs(q - p) / (2 * math.sin(abs(half)))
    n = max(1, math.ceil(2 * abs(half) * math.sqrt(r / (8 * tol))))
    t = w / abs(w)
    return [p + 2 * r * math.sin(abs(half) * k / n) * t * cmath.exp(1j * half * k / n) for k in range(n + 1)]


def outline(vs, tol=4e-4):
    """The points of the closed geodesic polygon with the vertices vs."""
    out = []
    for k in range(len(vs)):
        out += geo(vs[k], vs[(k + 1) % len(vs)], tol)[:-1]
    return out


def reflect(p, q, z):
    """The mirror image of z in the geodesic of the disc through p and q."""
    s = lambda z: (z - p) / (1 - p.conjugate() * z)
    u = s(q) / abs(s(q))
    w = (s(z) / u).conjugate() * u
    return (w + p) / (1 + p.conjugate() * w)


def regular(n, alpha):
    """The vertices of the regular n-gon of the disc with the centre 0 and the angles alpha, the first side round the angle 0."""
    c = math.cos(alpha / 2) / math.sqrt(math.cos(alpha / 2) ** 2 - math.sin(math.pi / n) ** 2)
    s = math.sqrt(c * c - 1)
    h = math.pi / n
    r = c * math.cos(h) - math.sqrt(s * s - (c * math.sin(h)) ** 2)
    return [r * cmath.exp(1j * (2 * k - 1) * h) for k in range(n)]


def angle(vs, k):
    """The angle of the geodesic polygon at its vertex k."""
    p, n = vs[k], len(vs)
    s = lambda z: (z - p) / (1 - p.conjugate() * z)
    a = abs(cmath.phase(s(vs[(k + 1) % n]) / s(vs[k - 1])))
    return a


def key(z):
    return (round(z.real, 6), round(z.imag, 6))


def tiling(vs, least):
    """The images of the polygon under reflections in the sides, as far as their diameter is at least `least`. Each entry
    is (vertices, number of reflections)."""
    todo, seen, out = [(vs, 0)], {key(sum(vs) / len(vs))}, []
    while todo:
        new = []
        for v, k in todo:
            out.append((v, k))
            for i in range(len(v)):
                p, q = v[i], v[(i + 1) % len(v)]
                w = [reflect(p, q, z) for z in v]
                m = key(sum(w) / len(w))
                if m not in seen and max(abs(a - b) for a in w for b in w) >= least:
                    seen.add(m)
                    new.append((w, k + 1))
        todo = new
    return out


def edges(tiles):
    """Each side of the tiles once."""
    seen = {}
    for v in tiles:
        for i in range(len(v)):
            p, q = v[i], v[(i + 1) % len(v)]
            seen.setdefault(frozenset((key(p), key(q))), (p, q))
    return list(seen.values())


def domain(top=80.0, n=40):
    """The boundary of the modular domain F from the height `top` on the left down, along the unit circle and up."""
    low = math.sqrt(3) / 2
    ys = [low * (top / low) ** (k / n) for k in range(n + 1)]
    arc = [cmath.exp(1j * (2 * math.pi / 3 - k / 24 * math.pi / 3)) for k in range(25)]
    return [-0.5 + 1j * y for y in reversed(ys)], arc, [0.5 + 1j * y for y in ys]


def image(m, top=80.0, n=40):
    """The points of the boundary of M(F), closed at the cusp."""
    a, b, c = domain(top, n)
    pts = [act(m, z) for z in a + b[1:-1] + c]
    if m[2] != 0:
        pts.append(complex(m[0] / m[2], 0))
    return pts


def xy(pts):
    return [(z.real, z.imag) for z in pts]
