"""A15, Chapter 6, fig:frbg-fixed-vector. The partition of A_4 into V_4 and four cyclic groups of order 3."""

import math
from itertools import permutations

from mhb.figlib import FULL, figure, tint

E = (0, 1, 2, 3)
G = [a for a in permutations(range(4)) if sum(a[i] > a[j] for i in range(4) for j in range(i, 4)) % 2 == 0]


def mul(a, b):
    return tuple(a[b[x]] for x in range(4))


def cycles(a):
    seen, out = set(), ""
    for x in range(4):
        if x not in seen:
            cyc = [x]
            while a[cyc[-1]] != x:
                cyc.append(a[cyc[-1]])
            seen |= set(cyc)
            if len(cyc) > 1:
                out += "(" + r"\ ".join(str(y + 1) for y in cyc) + ")"
    return out


V4 = [a for a in G if a != E and mul(a, a) == E]
PARTS = [V4]
for a in G:
    if a != E and a not in V4 and not any(a in p for p in PARTS):
        PARTS.append(sorted([a, mul(a, a)]))
assert sorted(a for p in PARTS for a in p) == sorted(set(G) - {E}) and [len(p) for p in PARTS] == [3, 2, 2, 2, 2]
assert cycles(PARTS[1][0]) != "" and any(cycles(a) == r"(1\ 2\ 3)" for p in PARTS for a in p)
ORDER = sorted(PARTS[1:], key=lambda p: min(cycles(a) for a in p))
assert r"(1\ 2\ 3)" in [cycles(a) for a in ORDER[0]]
ALT = ("Five long rounded shapes around one common point that is marked 1. The upper one is shaded, it has the letter M, and it contains three products of two transpositions. "
       "Each of the four others contains two cycles of length three. The first of them, on the right, has the letter K.")


@figure("a15-frbg-fixed-vector", size=(FULL * 0.85, 3.3), alt=ALT)
def petals(c):
    for k, part in enumerate([V4] + ORDER):
        ang = math.radians((90, 14, -40, -140, 166)[k])
        u, n = (math.cos(ang), math.sin(ang)), (-math.sin(ang), math.cos(ang))
        long, half = (2.55, 0.92) if k == 0 else (3.3, 0.7)
        pts = []
        for j in range(121):         # a petal with its corner at the common point
            t = math.pi * j / 120
            x, y = long * math.sin(t) ** 0.8, half * math.sin(2 * t) * (1.18 if k == 0 else 1.1)
            pts.append((x * u[0] + y * n[0], x * u[1] + y * n[1]))
        c.path(pts, closed=True, color="accent" if k == 0 else "ink", width=1.2, fill=tint("accent", 0.82) if k == 0 else None)
        if k == 0:
            for d, g in zip((0.98, 1.5, 2.02), part):
                c.label((0, d), cycles(g), pos="center", size="scriptsize")
            c.label((1.15, 2.1), "M", pos="right", size="small")
        else:
            for d, g in zip((1.35, 2.35), part):
                c.label((d * u[0], d * u[1]), cycles(g), pos="center", size="scriptsize")
            if k == 1:
                c.label((3.4 * u[0] + 0.05, 3.4 * u[1]), "K", pos="right", size="small")
    c.point((0, 0), r=2.8)
    c.label((0, -0.12), "1", pos="below", size="small")
