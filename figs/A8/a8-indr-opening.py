"""A8, Chapter 5, fig:indr-opening. The cosets of H = {1, (1 2)} in S_3 as the vertices of a triangle.

The program lists S_3 as permutations of {1, 2, 3}, forms the left cosets gH, and checks that g and g' lie in the same
coset exactly when g(3) = g'(3), so that the coset gH matches the vertex g(3). It checks that (1 3) and (2 3) send 3 to
1 and to 2, that the action of an element on the cosets is its action on the vertices, and that (1 3) fixes one coset
and (1 2 3) fixes none.
"""

import itertools

from mhb.figlib import FULL, figure

S3 = [dict(zip((1, 2, 3), p)) for p in itertools.permutations((1, 2, 3))]


def mul(a, b):
    return {i: a[b[i]] for i in (1, 2, 3)}


def key(g):
    return tuple(g[i] for i in (1, 2, 3))


E = {1: 1, 2: 2, 3: 3}
H = [E, {1: 2, 2: 1, 3: 3}]
COSETS = {frozenset(key(mul(g, h)) for h in H) for g in S3}
assert len(COSETS) == 3
for g in S3:
    for g2 in S3:
        same = frozenset(key(mul(g, h)) for h in H) == frozenset(key(mul(g2, h)) for h in H)
        assert same == (g[3] == g2[3])
T13 = {1: 3, 2: 2, 3: 1}
T23 = {1: 1, 2: 3, 3: 2}
R = {1: 2, 2: 3, 3: 1}
assert T13[3] == 1 and T23[3] == 2
NAME = {3: "H", 1: r"(1\ 3)H", 2: r"(2\ 3)H"}
FIXED = {}
for nm, g in (("t", T13), ("r", R)):
    # g sends the coset of vertex v to the coset of vertex g(v)
    for v in (1, 2, 3):
        rep = {1: T13, 2: T23, 3: E}[v]
        assert mul(g, rep)[3] == g[v]
    FIXED[nm] = sum(1 for v in (1, 2, 3) if g[v] == v)
assert FIXED == {"t": 1, "r": 0}

ALT = ("Left: a triangle with vertices 1 at the bottom left, 2 at the bottom right and 3 at the top. Next to vertex 3 "
       "is the coset H, next to vertex 1 the coset (1 3)H, next to vertex 2 the coset (2 3)H. Right: two copies of "
       "the triangle, with the cosets at the vertices. In the first, arrows show (1 3) exchanging H and (1 3)H and fixing (2 3)H, with "
       "the text 1 fixed below. In the second, arrows show (1 2 3) moving the cosets in a cycle, with 0 fixed below.")

POS = {1: (-0.9, 0.0), 2: (0.9, 0.0), 3: (0.0, 1.45)}
SIDE = {1: "below left", 2: "below right", 3: "above"}
SIDE2 = {1: "below left", 2: "below right", 3: "above"}


def triangle(c, dx, labels, size, side=SIDE):
    c.polygon([(POS[v][0] + dx, POS[v][1]) for v in (1, 2, 3)], color="muted", width=0.6)
    for v in (1, 2, 3):
        c.point((POS[v][0] + dx, POS[v][1]), label=labels[v], pos=side[v], size=size)


def arrows(c, dx, g, col):
    done = set()
    for v in (1, 2, 3):
        w = g[v]
        if w == v or (w, v) in done:
            continue
        done.add((v, w))
        both = g[w] == v
        p, q = (POS[v][0] + dx, POS[v][1]), (POS[w][0] + dx, POS[w][1])
        mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
        mid = (mx + 0.75 * (mx - dx), my + 0.75 * (my - 0.48))
        a = (p[0] + 0.1 * (mid[0] - p[0]), p[1] + 0.1 * (mid[1] - p[1]))
        b = (q[0] + 0.1 * (mid[0] - q[0]), q[1] + 0.1 * (mid[1] - q[1]))
        c.path([a, mid, b], color=col, width=0.8, arrow="<->" if both else "->", smooth=True)


@figure("a8-indr-opening", size=(FULL, 2.1), alt=ALT)
def opening(c):
    triangle(c, 0.0, {1: r"1 \leftrightarrow (1\ 3)H", 2: r"2 \leftrightarrow (2\ 3)H", 3: r"3 \leftrightarrow H"},
             "footnotesize")
    for k, (g, title, nm) in enumerate(((T13, r"(1\ 3)", "t"), (R, r"(1\ 2\ 3)", "r"))):
        dx = 3.9 + 3.3 * k
        triangle(c, dx, NAME, "scriptsize", SIDE2)
        arrows(c, dx, g, "accent")
        c.label((dx, 2.2), title, pos="center", size="footnotesize")
        c.text((dx, -0.95), f"{FIXED[nm]} fixed", size="footnotesize")
