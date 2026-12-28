"""A15, Chapter 9, fig:liet-unitary. The 28 isotropic points and the 63 secant lines of a Hermitian form on F_9^3, drawn with an element of order 7."""

from itertools import combinations, product
from math import atan2, cos, pi, sin

from mhb.figlib import FULL, figure, tint

F9 = list(product(range(3), repeat=2))
ZERO, ONE = (0, 0), (1, 0)


def add(x, y):
    return ((x[0] + y[0]) % 3, (x[1] + y[1]) % 3)


def mul(x, y):
    """The product of x0 + x1 i and y0 + y1 i with i^2 = -1."""
    return ((x[0] * y[0] - x[1] * y[1]) % 3, (x[0] * y[1] + x[1] * y[0]) % 3)


def herm(v, w):
    s = ZERO
    for x, y in zip(v, w):
        s = add(s, mul((x[0], -x[1] % 3), y))
    return s


def point(v):
    """The multiple of v whose first nonzero coordinate is 1."""
    x = next(x for x in v if x != ZERO)
    inverse = next(y for y in F9 if mul(x, y) == ONE)
    return tuple(mul(inverse, y) for y in v)


def times(m, v):
    out = []
    for row in m:
        s = ZERO
        for x, y in zip(row, v):
            s = add(s, mul(x, y))
        out.append(s)
    return tuple(out)


VECTORS = [v for v in product(F9, repeat=3) if any(x != ZERO for x in v)]
POINTS = sorted({point(v) for v in VECTORS if herm(v, v) == ZERO})
assert len(POINTS) == 28


def line(v, w):
    """The isotropic points of the plane that v and w span."""
    return frozenset(p for p in (point(tuple(add(mul(s, x), mul(t, y)) for x, y in zip(v, w))) for s in F9 for t in F9 if (s, t) != (ZERO, ZERO)) if p in SET)


SET = set(POINTS)
LINES = {line(v, w) for v, w in combinations(POINTS, 2)}
assert len(LINES) == 63 and all(len(t) == 4 for t in LINES) and all(sum(p in t for t in LINES) == 9 for p in POINTS)


def orbit(m, x, act):
    out = [x]
    while (y := act(m, out[-1])) != x:
        out.append(y)
    return out


def seven():
    """A matrix with orthonormal rows whose powers have only orbits of length 7 on the points. Its determinant is 1, since its fourth power is 1."""
    unit = [v for v in VECTORS if herm(v, v) == ONE]
    for u in unit:
        for v in unit:
            if herm(u, v) == ZERO:
                for w in unit:
                    if herm(u, w) == ZERO and herm(v, w) == ZERO:
                        m = (u, v, w)
                        if len(orbit(m, POINTS[0], lambda m, p: point(times(m, p)))) == 7 and len(orbit(m, VECTORS[0], times)) == 7:
                            return m


M = seven()
RINGS, seen = [], set()
for p in POINTS:
    if p not in seen:
        RINGS.append(orbit(M, p, lambda m, x: point(times(m, x))))
        seen.update(RINGS[-1])
assert [len(o) for o in RINGS] == [7] * 4
CLASSES, seen = [], set()
for t in sorted(LINES, key=sorted):
    if t not in seen:
        CLASSES.append(orbit(M, t, lambda m, x: frozenset(point(times(m, p)) for p in x)))
        seen.update(CLASSES[-1])
assert [len(o) for o in CLASSES] == [7] * 9
RADIUS, TURN = (1.0, 0.77, 0.54, 0.31), (0.0, 0.5, 0.0, 0.5)


def place(shift):
    """The points on the rings, where each orbit starts at its own place."""
    return {p: (r * cos(pi / 2 + 2 * pi * (k + s + t) / 7), r * sin(pi / 2 + 2 * pi * (k + s + t) / 7))
            for o, r, s, t in zip(RINGS, RADIUS, TURN, shift) for k, p in enumerate(o)}


def area(p, q, r):
    return abs((q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])) / 2


# The starts of the orbits are chosen such that no three points of a line are nearly on a straight line.
AT = max((place((0,) + s) for s in product(range(7), repeat=3)), key=lambda at: min(area(*(at[p] for p in t)) for o in CLASSES for t in combinations(sorted(o[0]), 3)))


def quad(t):
    """The four points of a line in the order of their angle around their center."""
    pts = [AT[p] for p in t]
    x, y = sum(p[0] for p in pts) / 4, sum(p[1] for p in pts) / 4
    return sorted(pts, key=lambda p: atan2(p[1] - y, p[0] - x))


ALT = ("Nine small pictures, five above and four below. Each shows the same 28 points on four rings of seven points around a common center. In each picture four of the "
       "points are marked and joined to a quadrilateral, one secant line. The nine quadrilaterals have different shapes.")


@figure("a15-liet-unitary", size=(FULL, 2.3), alt=ALT)
def unitary(c):
    for i, o in enumerate(CLASSES):
        cx, cy = (2.5 * i, 0.0) if i < 5 else (2.5 * (i - 5) + 1.25, -2.4)
        for r in RADIUS:
            c.circle((cx, cy), r, color="muted", width=0.3)
        pts = [(cx + x, cy + y) for x, y in quad(o[0])]
        c.polygon(pts, fill=tint("accent"), color="accent", width=1.3)
        for x, y in AT.values():
            on = (cx + x, cy + y) in pts
            c.point((cx + x, cy + y), r=2.2 if on else 1.1, color="accent" if on else "ink")
