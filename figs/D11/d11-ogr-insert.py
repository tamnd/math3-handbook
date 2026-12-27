"""D11, Chapter 9, fig:ogr-insert. One step of the insertion: a new player joins a path through the others.

Left: the path p_0 -> ... -> p_5 and a new player v above it. The players p_0, p_1 and p_3 beat v, and v beats p_2,
p_4 and p_5. The binary search asks about p_0, p_5, p_2 and p_1, in this order, and these arrows are coloured.
Right: v goes between p_1 and p_2. The method: the program runs the search of the text on this data, checks the
order of the questions and the place, and checks that the new list is a path.
"""

import math

from mhb.figlib import FULL, figure, tint

K = 6
ABOVE_V = {0, 1, 3}  # the p_i that beat v


def search():
    asked = [0, K - 1]
    assert 0 in ABOVE_V and K - 1 not in ABOVE_V
    lo, hi = 0, K - 1
    while hi - lo > 1:
        mid = (lo + hi) // 2
        asked.append(mid)
        if mid in ABOVE_V:
            lo = mid
        else:
            hi = mid
    return asked, lo, hi


ASKED, LO, HI = search()
assert ASKED == [0, 5, 2, 1] and (LO, HI) == (1, 2)
NEW = [f"p_{i}" for i in range(HI)] + ["v"] + [f"p_{i}" for i in range(HI, K)]


def wins(a, b):
    if a.startswith("p") and b.startswith("p"):
        return int(a[2:]) + 1 == int(b[2:])
    if b == "v":
        return int(a[2:]) in ABOVE_V
    return int(b[2:]) not in ABOVE_V


assert all(wins(NEW[i], NEW[i + 1]) for i in range(K))

S, R = 0.62, 0.09
ALT = ("Left: six dots p0 to p5 in a row joined by arrows to the right, and a dot v above them. Each pi has an arrow "
       "to or from v; the arrows that join v to p0, p1, p2 and p5 are coloured. p0, p1 and p3 point to v, and v "
       "points to the others. Right: seven dots in a row, p0, p1, v, p2, p3, p4, p5, joined by arrows to the right; "
       "the arrows from p1 to v and from v to p2 are coloured.")


def short(p, q, r=R):
    dx, dy = q[0] - p[0], q[1] - p[1]
    d = math.hypot(dx, dy)
    return (p[0] + dx * r / d, p[1] + dy * r / d), (q[0] - dx * r / d, q[1] - dy * r / d)


def row(c, names, y, hot=()):
    for i in range(len(names) - 1):
        a, b = short((i * S, y), ((i + 1) * S, y))
        hit = names[i] in hot and names[i + 1] in hot
        c.arrow(a, b, color="accent" if hit else "ink", width=1.4 if hit else 0.9)
    for i, nm in enumerate(names):
        c.point((i * S, y), r=2.2)
        c.label((i * S, y - 0.2), nm, pos="center")


@figure("d11-ogr-insert", size=(FULL, 1.9), panels=2, alt=ALT)
def insert(left, right):
    names = [f"p_{i}" for i in range(K)]
    v = ((K - 1) * S / 2, 1.05)
    for i in range(K):
        p = (i * S, 0.0)
        a, b = short(p, v) if i in ABOVE_V else short(v, p)
        q = i in ASKED
        left.arrow(a, b, color="accent" if q else tint("ink", 0.4), width=1.2 if q else 0.6)
    row(left, names, 0.0)
    left.point(v, r=2.2)
    left.label((v[0], v[1] + 0.2), "v", pos="center")
    row(right, NEW, 0.0, hot={"p_1", "v", "p_2"})
