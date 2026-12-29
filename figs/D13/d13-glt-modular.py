"""D13, Chapter 9, fig:glt-modular. The matroid M(K4) drawn as six points and four lines of three points. The points
are the edges of K4; the lines of three points are the triangles. Left: the line {12, 13, 23} is modular. Right: the
line {12, 34} is not modular, since it and the line {13, 24} meet in the empty flat. Checked below: the lines of three
points are exactly the triangles, the rank of each flat comes from r(A) = 4 - components, the modular equation holds for
the line {12, 13, 23} and every flat, and it fails for {12, 34} and {13, 24}."""

from itertools import combinations

from mhb.figlib import figure

V = [1, 2, 3, 4]
E = ["12", "13", "14", "23", "24", "34"]


def rank(A):
    comp = {v: v for v in V}

    def find(v):
        while comp[v] != v:
            v = comp[v]
        return v
    r = 0
    for e in A:
        a, b = find(int(e[0])), find(int(e[1]))
        if a != b:
            comp[a] = b
            r += 1
    return r


def cl(A):
    return frozenset(e for e in E if rank(set(A) | {e}) == rank(A))


FLATS = {cl(A) for k in range(7) for A in combinations(E, k)}


def modular(x):
    return all(rank(x) + rank(y) == rank(x & y) + rank(cl(x | y)) for y in FLATS)


A, B, C = (0.0, 0.0), (2.4, 0.0), (1.2, 2.0)
D = ((B[0] + C[0]) / 2, (B[1] + C[1]) / 2)
Ep = ((A[0] + C[0]) / 2, (A[1] + C[1]) / 2)
G = ((A[0] + B[0] + C[0]) / 3, (A[1] + B[1] + C[1]) / 3)
PT = {"13": A, "24": B, "12": C, "14": D, "23": Ep, "34": G}
LINES = [("13", "23", "12"), ("24", "14", "12"), ("13", "34", "14"), ("24", "34", "23")]
POS = {"13": "below left", "24": "below right", "12": "above", "14": "right", "23": "left", "34": "below"}

TRIS = {frozenset(t) for t in LINES}
assert TRIS == {f for f in FLATS if rank(f) == 2 and len(f) == 3}
assert modular(frozenset({"12", "13", "23"}))
assert not modular(frozenset({"12", "34"}))
x, y = frozenset({"12", "34"}), frozenset({"13", "24"})
assert rank(x & y) == 0 and rank(cl(x | y)) == 3

ALT = ("Two copies of the same drawing of the cycle matroid of K4: six points and four lines of three points. The "
       "corners of a triangle are 13 at the lower left, 24 at the lower right and 12 at the top; 23 is the midpoint "
       "of the left side, 14 the midpoint of the right side, and 34 the center. The lines of three points are "
       "13 23 12, 24 14 12, 13 34 14 and 24 34 23. Left: the line 13 23 12 is thick. Right: the line through 12 "
       "and 34 is thick, and the line through 13 and 24 is dashed; these two lines have no common point.")


@figure("d13-glt-modular", size=(5.3, 2.1), aspect="equal", alt=ALT)
def modular_fig(c):
    for k, ox in enumerate([0.0, 3.6]):
        def at(p):
            return (ox + p[0], p[1])
        for a, b, d in LINES:
            thick = k == 0 and {a, b, d} == {"13", "23", "12"}
            c.segment(at(PT[a]), at(PT[d]), color="accent" if thick else "ink", width=1.8 if thick else 0.7)
        if k == 1:
            c.segment(at(PT["12"]), at(PT["34"]), color="accent", width=1.8)
            c.segment(at(PT["13"]), at(PT["24"]), color="accent", width=1.2, dash="dashed")
        for e, p in PT.items():
            c.point(at(p), label=e, pos=POS[e], r=1.3)
