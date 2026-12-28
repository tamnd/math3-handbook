"""A15, Chapter 9, fig:liet-transvection. The transvection v -> v + b(a, v)a with a = 1000 on the picture of fig:liet-opening."""

from itertools import combinations, product
from math import atan2, cos, hypot, pi, sin

from mhb.figlib import WIDE, figure

SETS = {(1, 0, 0, 0): {1, 2}, (0, 1, 0, 0): {2, 3}, (0, 0, 1, 0): {4, 5}, (0, 0, 0, 1): {5, 6}}


def b(x, y):
    return (x[0] * y[1] + x[1] * y[0] + x[2] * y[3] + x[3] * y[2]) % 2


def pair(v):
    """The pair of letters 1, ..., 6 of a vector: a sum of pairs is an even subset, up to its complement."""
    s = set()
    for e, t in zip(SETS, v):
        s ^= SETS[e] if t else set()
    return frozenset(s if len(s) == 2 else set(range(1, 7)) - s)


VEC = [v for v in product((0, 1), repeat=4) if any(v)]
VECTOR = {pair(v): v for v in VEC}
assert len(VECTOR) == 15 and all((b(u, v) == 0) == (not pair(u) & pair(v)) for u, v in combinations(VEC, 2))
LINES = [t for t in combinations(VEC, 3) if tuple(sum(c) % 2 for c in zip(*t)) == (0,) * 4 and b(t[0], t[1]) == 0]
assert len(LINES) == 15 and all(sum(v in t for t in LINES) == 3 for v in VEC)


def m5(k):
    return (k - 1) % 5 + 1


def polar(r, k):
    """The point at distance r in the direction number k of the pentagon, with number 0 on top."""
    return (r * cos(pi / 2 + 2 * pi * k / 5), r * sin(pi / 2 + 2 * pi * k / 5))


# The pairs {k, k+1} are the corners, {j, 6} the middle points of the edges, and {m-1, m+1} the inner points.
R, INNER = 3.0, 0.95
POS = {}
for s in range(5):
    k = m5(1 + 2 * s)
    POS[frozenset((k, m5(k + 1)))] = polar(R, s)
for j in range(1, 6):
    p, q = POS[frozenset((m5(j + 1), m5(j + 2)))], POS[frozenset((m5(j + 3), m5(j + 4)))]
    POS[frozenset((j, 6))] = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    c = POS[frozenset((m5(j + 2), m5(j + 3)))]
    d = (c[0] ** 2 + c[1] ** 2) ** 0.5
    POS[frozenset((m5(j - 1), m5(j + 1)))] = (c[0] * INNER / d, c[1] * INNER / d)
AT = {v: POS[pair(v)] for v in VEC}


def circle3(p, q, r, n=60):
    """The arc of the circle from p through q to r."""
    ax, ay, bx, by, cx, cy = *p, *q, *r
    d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    u = ((ax * ax + ay * ay) * (by - cy) + (bx * bx + by * by) * (cy - ay) + (cx * cx + cy * cy) * (ay - by)) / d
    v = ((ax * ax + ay * ay) * (cx - bx) + (bx * bx + by * by) * (ax - cx) + (cx * cx + cy * cy) * (bx - ax)) / d
    rad = ((ax - u) ** 2 + (ay - v) ** 2) ** 0.5
    a0, a1, a2 = (atan2(y - v, x - u) for x, y in (p, q, r))
    if not (a1 - a0) % (2 * pi) < (a2 - a0) % (2 * pi):
        a0, a2 = a2, a0
    span = (a2 - a0) % (2 * pi)
    return [(u + rad * cos(a0 + span * t / n), v + rad * sin(a0 + span * t / n)) for t in range(n + 1)]


def shape(line):
    """The segment or the arc of a line of three points."""
    pts = [AT[v] for v in line]
    p, q = max(combinations(pts, 2), key=lambda t: (t[0][0] - t[1][0]) ** 2 + (t[0][1] - t[1][1]) ** 2)
    m = next(x for x in pts if x not in (p, q))
    cross = (q[0] - p[0]) * (m[1] - p[1]) - (q[1] - p[1]) * (m[0] - p[0])
    if abs(cross) < 1e-9:
        return [p, q]
    ends = [x for x in pts if abs((x[0] ** 2 + x[1] ** 2) ** 0.5 - INNER) < 1e-9]
    middle = next(x for x in pts if x not in ends)
    assert len(ends) == 2
    return circle3(ends[0], middle, ends[1])


A = (1, 0, 0, 0)


def tau(v):
    return tuple((x + b(A, v) * y) % 2 for x, y in zip(v, A))


FIXED = [v for v in VEC if tau(v) == v]
PAIRS = [(v, tau(v)) for v in VEC if v < tau(v)]
THROUGH = [t for t in LINES if A in t]
assert len(FIXED) == 7 and len(PAIRS) == 4 and len(THROUGH) == 3 and {v for t in THROUGH for v in t} == set(FIXED)


def bow(p, q, h, cut, n=30):
    """A curve from p to q with the height h to the left of the way, shortened by cut at both ends."""
    d = hypot(q[0] - p[0], q[1] - p[1])
    u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    out = []
    for i in range(n + 1):
        t = cut / d + (1 - 2 * cut / d) * i / n
        k = 4 * h * t * (1 - t)
        out.append((p[0] + u[0] * d * t - u[1] * k, p[1] + u[1] * d * t + u[0] * k))
    return out


# The arrow between two middle points is bent, since two inner points lie on the segment.
BOW = {t: -0.62 if all(hypot(*AT[v]) > INNER + 1e-9 for v in t) and {hypot(*AT[t[0]]), hypot(*AT[t[1]])} != {R} and abs(AT[t[0]][1] - AT[t[1]][1]) < 1e-9 else 0.0 for t in PAIRS}
assert sorted(BOW.values()) == [-0.62, 0.0, 0.0, 0.0]
ALT = ("The 15 points of a pentagon with its corners, middle points of edges and inner points. The top corner a = 1000 is large. Three thick lines go through it, the "
       "two edges and the segment down to the middle of the opposite edge, and their seven points are black. Four dashed arrows with two tips, one of them bent, join the eight other "
       "points, which are colored, in pairs: PAIRS.")
ALT = ALT.replace("PAIRS", ", ".join(" and ".join("".join(map(str, v)) for v in t) for t in PAIRS))


@figure("a15-liet-transvection", size=(WIDE * 0.86, 3.3), alt=ALT)
def transvection(c):
    for t in LINES:
        c.path(shape(t), color="ink" if t in THROUGH else "muted", width=1.8 if t in THROUGH else 0.5)
    for v, w in PAIRS:
        c.path(bow(AT[v], AT[w], BOW[v, w], 0.16), color="accent", width=1.4, dash="dashed", arrow="<->")
    for v, p in AT.items():
        r = hypot(*p)
        c.point(p, r=4.6 if v == A else 2.8, color="ink" if v in FIXED else "accent")
        word = "".join(map(str, v))
        if abs(r - INNER) < 1e-9:
            c.label((p[0] * 1.5, p[1] * 1.5), word, pos="center", size="scriptsize", halo=True)
        else:
            out = 1 + 0.42 / r
            c.label((p[0] * out, p[1] * out), "a = 1000" if v == A else word, pos="center", size="scriptsize")
