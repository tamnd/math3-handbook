"""D13, Chapter 9, fig:glt-broken. K4 with the edge order 12 < 13 < 14 < 23 < 24 < 34 and its broken circuits with
two edges. Checked: the circuits are the cycles of K4 (found by the rank r(A) = 4 - components); the broken circuits
that contain no other broken circuit are the four sets {13, 23}, {14, 24}, {14, 34}, {24, 34}, each from a triangle
without its least edge; the numbers of sets of each size with no broken circuit are 1, 6, 11, 6."""

from itertools import combinations

from mhb.figlib import figure

V = [1, 2, 3, 4]
E = [(1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4)]


def rank(A):
    comp = {v: v for v in V}

    def find(v):
        while comp[v] != v:
            v = comp[v]
        return v
    r = 0
    for u, v in A:
        a, b = find(u), find(v)
        if a != b:
            comp[a] = b
            r += 1
    return r


DEP = [frozenset(A) for k in range(7) for A in combinations(E, k) if rank(A) < len(A)]
CIRC = [C for C in DEP if not any(D < C for D in DEP)]
assert len(CIRC) == 7
BROKEN = [C - {min(C)} for C in CIRC]
MINIMAL = sorted((B for B in BROKEN if not any(B2 < B for B2 in BROKEN)), key=sorted)
assert [sorted(B) for B in MINIMAL] == [[(1, 3), (2, 3)], [(1, 4), (2, 4)], [(1, 4), (3, 4)], [(2, 4), (3, 4)]]
NBC = [sum(1 for A in combinations(E, k) if not any(B <= set(A) for B in BROKEN)) for k in range(7)]
assert NBC == [1, 6, 11, 6, 0, 0, 0]
TRI = {B: next(C for C in CIRC if len(C) == 3 and B < C) for B in MINIMAL}

# vertex 4 in the center of the triangle 1, 2, 3
BIG = {1: (0.0, 0.0), 2: (1.6, 0.0), 3: (0.8, 1.386), 4: (0.8, 0.462)}
SMALL = {v: (x * 0.42, y * 0.42) for v, (x, y) in BIG.items()}
OFF = {(1, 2): (0, -0.13), (1, 3): (-0.13, 0.07), (2, 3): (0.13, 0.07), (1, 4): (0.02, 0.12), (2, 4): (-0.02, 0.12),
       (3, 4): (0.12, 0.0)}


def name(e):
    return f"{e[0]}{e[1]}"


ALT = ("Left: K4 drawn as a triangle with the vertices 1 at the lower left, 2 at the lower right and 3 at the top, and "
       "the vertex 4 in the middle, joined to the three corners. Each edge carries its name; the edges are ordered "
       "12, 13, 14, 23, 24, 34. Right: four small copies of the same drawing, one for each triangle. In each copy "
       "the least edge of the triangle is dashed and the other two edges are thick; the two thick edges form a "
       "broken circuit. The four broken circuits are 13 23, 14 24, 14 34 and 24 34.")


@figure("d13-glt-broken", size=(5.3, 1.9), aspect="equal", alt=ALT)
def broken(c):
    for u, v in E:
        p, q = BIG[u], BIG[v]
        c.segment(p, q, color="ink", width=0.9)
        m = ((p[0] + q[0]) / 2 + OFF[(u, v)][0], (p[1] + q[1]) / 2 + OFF[(u, v)][1])
        c.label(m, name((u, v)), pos="center", size="scriptsize", color="accent")
    for v, pos in [(1, "below left"), (2, "below right"), (3, "above"), (4, "below")]:
        c.point(BIG[v], label=str(v), pos=pos, r=1.3)
    for i, B in enumerate(MINIMAL):
        ox = 2.35 + i * 0.85
        least = min(TRI[B])
        for e in E:
            p = (ox + SMALL[e[0]][0], 0.35 + SMALL[e[0]][1])
            q = (ox + SMALL[e[1]][0], 0.35 + SMALL[e[1]][1])
            if e in B:
                c.segment(p, q, color="accent", width=1.6)
            elif e == least:
                c.segment(p, q, color="ink", width=0.8, dash="dashed")
            else:
                c.segment(p, q, color="light", width=0.5)
        for v in V:
            c.point((ox + SMALL[v][0], 0.35 + SMALL[v][1]), r=0.8)
        c.label((ox + 0.336, 0.2), r"\{" + ", ".join(name(e) for e in sorted(B)) + r"\}", pos="below",
                size="scriptsize")
