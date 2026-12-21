"""A8, Chapter 7, fig:bpq-frobenius. The Frobenius group F_20 of the maps x -> ax + b on Z/5.

The program lists the 20 maps x -> ax + b with a in {1, 2, 3, 4} and b in Z/5 and checks that they form a group under
composition. It checks that the stabilizer H_t of each point t has order 4, that two stabilizers meet in 1, that each
element other than 1 fixes at most one point, and that the elements that fix no point are the 4 translations
x -> x + b with b != 0. So 20 = 1 + 5 * 3 + 4, and the translations with 1 form a normal subgroup N of order 5.
"""

import math

from mhb.figlib import FULL, figure

G = [(a, b) for a in range(1, 5) for b in range(5)]


def comp(f, g):
    return ((f[0] * g[0]) % 5, (f[0] * g[1] + f[1]) % 5)


def act(f, x):
    return (f[0] * x + f[1]) % 5


assert all(comp(f, g) in G for f in G for g in G)
E = (1, 0)
STAB = {t: [f for f in G if act(f, t) == t] for t in range(5)}
assert all(len(s) == 4 for s in STAB.values())
assert all(set(STAB[s]) & set(STAB[t]) == {E} for s in range(5) for t in range(5) if s != t)
FIX = {f: [x for x in range(5) if act(f, x) == x] for f in G}
assert all(len(FIX[f]) <= 1 for f in G if f != E)
FREE = [f for f in G if not FIX[f]]
assert sorted(FREE) == [(1, b) for b in range(1, 5)]
N = FREE + [E]
assert all(comp(comp(g, n), next(h for h in G if comp(h, g) == E)) in N for g in G for n in N)
assert 1 + 5 * 3 + 4 == len(G)

ALT = ("Left: five points 0 to 4 at the corners of a regular pentagon, each in its own color. Arrows show the map x "
       "to 2x, which fixes 0 and moves 1 to 2 to 4 to 3 to 1. Right: a row of 20 cells. The first is the identity, "
       "the next 4 are gray and stand for the translations, and then come five blocks of 3 cells, one block in the "
       "color of each point, for the elements other than 1 that fix that point. A brace over the identity and the "
       "translations is marked N, of order 5.")

COL = ["series1", "series2", "series3", "series4", "series5"]


@figure("a8-bpq-frobenius", size=(FULL, 1.8), alt=ALT)
def frobenius(c):
    R = 1.25
    P = [(R * math.cos(math.radians(90 - 72 * t)), R * math.sin(math.radians(90 - 72 * t))) for t in range(5)]
    for t in range(5):
        c.segment(P[t], P[(t + 1) % 5], color="light", width=0.5)
    f = (2, 0)
    for t in range(1, 5):
        u = act(f, t)
        p, q = P[t], P[u]
        c.arrow((0.85 * p[0] + 0.15 * q[0], 0.85 * p[1] + 0.15 * q[1]),
                (0.15 * p[0] + 0.85 * q[0], 0.15 * p[1] + 0.85 * q[1]), color="muted", width=0.5)
    for t in range(5):
        c.point(P[t], str(t), pos=90 - 72 * t, color=COL[t], r=2.6)
    c.label((0, 0.6), r"x \mapsto 2x", pos="center", size="footnotesize", color="muted")
    x0, s, y = 2.4, 0.46, 0.0
    cells = [("ink", None)] + [("muted", None)] * 4 + [(COL[t], t) for t in range(5) for _ in range(3)]
    for i, (col, t) in enumerate(cells):
        x = x0 + i * s + (0.15 if i >= 1 else 0) + (0.15 if i >= 5 else 0) + 0.08 * max(0, (i - 5) // 3)
        sq = [(x, y), (x + s - 0.06, y), (x + s - 0.06, y + s), (x, y + s)]
        if i == 0:
            c.polygon(sq, color="ink", width=0.6)
            c.label((x + s / 2 - 0.03, y + s / 2), "1", pos="center", size="scriptsize")
        else:
            c.region(sq, color=col, k=0.3 if col != "muted" else 0.5)
        if i == 4:
            n_end = x + s - 0.06
        if t is not None and (i - 5) % 3 == 1:
            c.label((x + s / 2 - 0.03, y), "H_" + str(t) + r"\setminus 1", pos="below", size="scriptsize",
                    color=COL[t])
    c.brace((x0, y + s + 0.1), (n_end, y + s + 0.1), "N", size="footnotesize")
    c.text((x0 + 3.2, y - 0.75), "translations fix no point; each other element fixes one", pos="right",
           size="scriptsize", color="muted")
