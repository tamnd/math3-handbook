"""Shared computations for the figures of N10, Chapter 9 (no figure here): the linear horseshoe of the square
S = [0, 1]^2 with its bend, the points of its invariant set by their itineraries, and the Hénon map in the form
F(u, w) = (a - u^2 + b w, u) with the square Q = [-R, R]^2 and the periodic orbits of alg:hors-periodic.

The functions follow the Go package examples/N10/horseshoe in floating point.
"""

import math


def hmap(p):
    """The linear horseshoe f on V0 = [0, 1/3] x [0, 1], the middle strip and V1 = [2/3, 1] x [0, 1]. The middle
    strip goes onto the half annulus to the right of S with the centre (1, 1/2) and the radii 1/6 and 1/2."""
    x, y = p
    if x <= 1 / 3:
        return (3 * x, y / 3)
    if x >= 2 / 3:
        return (3 - 3 * x, 1 - y / 3)
    th = 3 * math.pi * (x - 0.5)
    r = 0.5 - y / 3
    return (1 + r * math.cos(th), 0.5 + r * math.sin(th))


def hinv(p):
    """The inverse of f on the horizontal strips H0 = [0, 1] x [0, 1/3] and H1 = [0, 1] x [2/3, 1]."""
    x, y = p
    if y <= 1 / 3:
        return (x / 3, 3 * y)
    return (1 - x / 3, 3 - 3 * y)


def tent_interval(w):
    """The interval of the points t of [0, 1] with T^k(t) in I_{w_k} for k < len(w), for the tent map T of slope 3:
    g_{w_0}(g_{w_1}(... [0, 1])) with g_0(t) = t/3 and g_1(t) = 1 - t/3."""
    lo, hi = 0.0, 1.0
    for s in reversed(w):
        lo, hi = (lo / 3, hi / 3) if s == 0 else (1 - hi / 3, 1 - lo / 3)
    return lo, hi


def words(n):
    return [[(c >> (n - 1 - k)) & 1 for k in range(n)] for c in range(2 ** n)]


def wstr(w):
    return "".join(str(s) for s in w)


def side(x):
    return 0 if x < 0.5 else 1


def code(p, n):
    """The symbols s_{-n} ... s_{n-1} of p, or None if the orbit leaves V0 u V1."""
    out = []
    q = p
    for _ in range(n):
        if 1 / 3 < q[0] < 2 / 3 or not (0 <= q[0] <= 1 and 0 <= q[1] <= 1):
            return None
        out.append(side(q[0]))
        q = hmap(q)
    back = []
    q = p
    for _ in range(n):
        if 1 / 3 < q[1] < 2 / 3:
            return None
        q = hinv(q)
        back.append(side(q[0]))
    return list(reversed(back)) + out


def periodic_point(w):
    """The point of the invariant set whose itinerary repeats w in both directions."""
    x = y = 0.0
    for _ in range(40):
        for s in reversed(w):
            x = x / 3 if s == 0 else 1 - x / 3
        for s in w:
            y = y / 3 if s == 0 else 1 - y / 3
    return (x, y)


def henon(a, b):
    return lambda p: (a - p[0] ** 2 + b * p[1], p[0])


def henon_inv(a, b):
    return lambda p: (p[1], (p[0] - a + p[1] ** 2) / b)


def radius(a, b):
    beta = 1 + abs(b)
    return (beta + math.sqrt(beta * beta + 4 * a)) / 2


def floor(a, b):
    return math.sqrt(a - (1 + abs(b)) * radius(a, b))


def orbit(a, b, w, steps=80):
    """The periodic orbit u_0, ..., u_{n-1} of F with the signs w, by the contraction of thm:hors-henon."""
    n = len(w)
    sg = [1 if s else -1 for s in w]
    u = [sg[k] * radius(a, b) for k in range(n)]
    for _ in range(steps):
        u = [sg[k] * math.sqrt(a - u[(k + 1) % n] + b * u[(k - 1) % n]) for k in range(n)]
    return u


def H(a, b):
    """The Hénon map H(x, y) = (1 - a x^2 + y, b x)."""
    return lambda p: (1 - a * p[0] ** 2 + p[1], b * p[0])
