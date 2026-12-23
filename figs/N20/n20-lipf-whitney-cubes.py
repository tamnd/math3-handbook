"""N20, Chapter 2, fig:lipf-whitney-cubes. The Whitney cubes of the complement of a point and of a closed disc.

The maximal dyadic squares Q with diam Q <= d(Q, F). The program finds them by cutting the squares that fail, and checks that
there are 36 squares of the side 1/2 for F = {0}, that d(Q, F) < 4 diam Q, and that touching squares have sides with a ratio of
at most 4.
"""

import math

from mhb.figlib import FULL, figure


def nearest(c, x, s):
    """The point of the interval [x, x + s] nearest to c, as a distance."""
    return max(x - c, c - x - s, 0.0)


def distance(q, center, r):
    """The distance of the square q = (x, y, side) from the closed disc (center, r); r = 0 is a point."""
    x, y, s = q
    return max(math.hypot(nearest(center[0], x, s), nearest(center[1], y, s)) - r, 0.0)


def whitney(start, center, r, least):
    good, todo = [], list(start)
    while todo:
        x, y, s = todo.pop()
        if math.sqrt(2) * s <= distance((x, y, s), center, r) + 1e-12:
            good.append((x, y, s))
        elif s / 2 >= least:
            h = s / 2
            todo += [(x, y, h), (x + h, y, h), (x, y + h, h), (x + h, y + h, h)]
    return good


def check(cubes, center, r):
    for q in cubes:
        assert distance(q, center, r) < 4 * math.sqrt(2) * q[2]
    for i, (x, y, s) in enumerate(cubes):
        for a, b, t in cubes[:i]:
            if x <= a + t and a <= x + s and y <= b + t and b <= y + s:
                assert 1 / 4 <= s / t <= 4


FOUR = [(x, y, 4) for x in (-4, 0) for y in (-4, 0)]
assert all(math.sqrt(2) * 4 > distance(q, (0, 0), 0) for q in FOUR)
POINT = whitney(FOUR, (0, 0), 0, 1 / 16)
assert sum(math.isclose(s, 1 / 2) for _, _, s in POINT) == 36
assert sum(math.isclose(s, 1) for _, _, s in POINT) == 36
check(POINT, (0, 0), 0)
C, RAD = (1, 1), 1 / 2
UNIT = [(x, y, 1) for x in (0, 1) for y in (0, 1)]
assert all(math.sqrt(2) > distance(q, C, RAD) for q in UNIT)
DISC = whitney(UNIT, C, RAD, 1 / 32)
check(DISC, C, RAD)
assert math.isclose(max(s for _, _, s in DISC), 1 / 4) and math.isclose(min(s for _, _, s in DISC), 1 / 32)


def edges(cubes, unit):
    """The sides of the squares as few long segments: unit pieces without repeats, joined along each line."""
    rows = {}
    for x, y, s in cubes:
        a, b, n = round(x / unit), round(y / unit), round(s / unit)
        for i in range(n):
            for key, at in ((("h", b), a + i), (("h", b + n), a + i), (("v", a), b + i), (("v", a + n), b + i)):
                rows.setdefault(key, set()).add(at)
    out = []
    for (kind, level), at in sorted(rows.items()):
        run = sorted(at)
        first = last = run[0]
        for k in run[1:] + [None]:
            if k is not None and k == last + 1:
                last = k
                continue
            p, q = (first * unit, level * unit), ((last + 1) * unit, level * unit)
            out.append((p, q) if kind == "h" else (p[::-1], q[::-1]))
            first = last = k
    return out


ALT = ("Two panels of squares. (a) Squares of the sides 1, 1/2, 1/4, 1/8 and 1/16 around a dot. They become smaller toward the "
       "dot. The ring of the 36 squares of side 1/2 is shaded. (b) A grey disc with squares around it. The squares are large "
       "in the corners and become smaller toward the circle.")


@figure("n20-lipf-whitney-cubes", size=(FULL * 0.95, 2.6), panels=2, share=False, alt=ALT)
def draw(one, two):
    inside = [(x, y, s) for x, y, s in POINT if s <= 1 and max(abs(x + s / 2), abs(y + s / 2)) < 2]
    assert sum(math.isclose(s, 1 / 2) for _, _, s in inside) == 36
    for x, y, s in inside:
        if math.isclose(s, 1 / 2):
            one.region([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], color="accent", k=0.7)
    for p, q in edges(inside, 1 / 16):
        one.segment(p, q, color="ink", width=0.45)
    one.point((0, 0), color="accent", r=1.5)
    two.circle(C, RAD, color="ink", width=0.9, fill="light")
    for p, q in edges(DISC, 1 / 32):
        two.segment(p, q, color="ink", width=0.35)
