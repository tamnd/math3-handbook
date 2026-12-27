"""A15, Chapter 5, fig:fusn-embedded. The graph of the Sylow 2-subgroups: an edge joins two that meet in more than 1."""

from itertools import combinations, product
from math import cos, pi, sin

from mhb.figlib import FULL, figure


def mul(p, q):
    return tuple(p[i] for i in q)


def inv(p):
    out = [0] * len(p)
    for i, j in enumerate(p):
        out[j] = i
    return tuple(out)


def closure(gens):
    one = tuple(range(len(gens[0])))
    seen, todo = {one}, [one]
    while todo:
        g = todo.pop()
        for h in gens:
            k = mul(g, h)
            if k not in seen:
                seen.add(k)
                todo.append(k)
    return frozenset(seen)


def sylows(group, P):
    return list({frozenset(mul(g, mul(x, inv(g))) for x in P) for g in group})


def parts(S):
    out, left = [], set(range(len(S)))
    while left:
        part, todo = set(), [left.pop()]
        while todo:
            i = todo.pop()
            part.add(i)
            new = {j for j in left if len(S[i] & S[j]) > 1}
            left -= new
            todo += new
        out.append(sorted(part))
    return sorted(out, key=len)


S3 = closure([(1, 0, 2), (1, 2, 0)])
S4 = closure([(1, 2, 3, 0), (1, 0, 2, 3)])
a = tuple([2 * u % 5 for u in range(5)] + [5 + (-v) % 3 for v in range(3)])
b = tuple([(u + 1) % 5 for u in range(5)] + [5, 6, 7])
d = tuple([0, 1, 2, 3, 4] + [5 + (v + 1) % 3 for v in range(3)])
H = closure([a, b, d])
assert (len(S3), len(S4), len(H)) == (6, 24, 60)
DATA = [(sylows(S3, closure([(1, 0, 2)])), "S_3"), (sylows(H, closure([a])), "|H| = 60"), (sylows(S4, closure([(1, 2, 3, 0), (2, 1, 0, 3)])), "S_4")]
assert [[len(p) for p in parts(S)] for S, _ in DATA] == [[1] * 3, [3] * 5, [3]]
ALT = ("Three graphs. Left, for S3: three points without edges. Middle, for a group of order 60: fifteen points in five separate triangles. "
       "Right, for S4: three points that form one triangle, with the letter V in the middle.")


@figure("a15-fusn-embedded", size=(FULL, 2.2), alt=ALT)
def embedded(c):
    def triangle(x, y, r):
        return [(x + r * cos(pi / 2 + 2 * pi * k / 3), y + r * sin(pi / 2 + 2 * pi * k / 3)) for k in range(3)]

    place = {}
    for i, p in enumerate(parts(DATA[0][0])):
        place[(0, p[0])] = triangle(0, 0, 0.95)[i]
    for i, p in enumerate(parts(DATA[1][0])):
        x, y = 4.9 + 1.45 * cos(pi / 2 + 2 * pi * i / 5), 0.12 + 1.35 * sin(pi / 2 + 2 * pi * i / 5)
        for k, q in zip(p, triangle(x, y, 0.45)):
            place[(1, k)] = q
    for k, q in zip(parts(DATA[2][0])[0], triangle(9.8, 0, 0.95)):
        place[(2, k)] = q
    for n, (S, name) in enumerate(DATA):
        for i, j in combinations(range(len(S)), 2):
            if len(S[i] & S[j]) > 1:
                c.segment(place[(n, i)], place[(n, j)], color="accent", width=1.0)
        for i in range(len(S)):
            c.point(place[(n, i)], r=2.6)
        c.label(((0, 4.9, 9.8)[n], -1.75), name, pos="center", size="small")
    c.label((9.8, 0), "V", pos="center", size="small", color="accent")
