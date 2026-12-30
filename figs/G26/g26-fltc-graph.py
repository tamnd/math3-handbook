"""G26, Chapter 4, fig:fltc-graph. The step of Balinski's theorem in the cube [0, 1]^3.

The set S = {(1, 0, 0), (0, 1, 0)} and the vertex v0 = (0, 0, 1) lie on the plane x1 + x2 + x3 = 1, and
l(x) = x1 + x2 + x3. The program checks that each arrow is an edge of the cube with both ends outside S, that l
grows along the arrows up to (1, 1, 1) and falls along the arrow from v0 to (0, 0, 0), that every vertex outside S
with l >= 1 has a path of up arrows to (1, 1, 1), and that the remaining graph is connected.
"""

from itertools import product

from mhb.figlib import figure

VERTS = list(product((0, 1), repeat=3))
EDGES = [(p, q) for p in VERTS for q in VERTS if p < q and sum(a != b for a, b in zip(p, q)) == 1]
S = [(1, 0, 0), (0, 1, 0)]
V0 = (0, 0, 1)
TOP = (1, 1, 1)
ell = sum
assert all(ell(s) == 1 for s in S) and ell(V0) == 1

UP = [((0, 0, 1), (1, 0, 1)), ((1, 0, 1), TOP), ((0, 1, 1), TOP), ((1, 1, 0), TOP)]
DOWN = [(V0, (0, 0, 0))]
EDGESET = {frozenset(e) for e in EDGES}
for a, b in UP + DOWN:
    assert frozenset((a, b)) in EDGESET and a not in S and b not in S
assert all(ell(b) > ell(a) for a, b in UP) and all(ell(b) < ell(a) for a, b in DOWN)

nxt = dict(UP)
for v in VERTS:
    if v not in S and ell(v) >= 1 and v != TOP:
        w = v
        while w != TOP:
            w = nxt[w]

REST = [e for e in EDGES if e[0] not in S and e[1] not in S]
seen, todo = set(), [TOP]
while todo:
    v = todo.pop()
    if v not in seen:
        seen.add(v)
        todo.extend(q if p == v else p for p, q in REST if v in (p, q))
assert seen == set(VERTS) - set(S) and len(REST) == 12 - 6


def screen(v):
    x, y, z = v
    return (x - 0.5 * y, z + 0.35 * y)


ALT = ("A cube drawn in perspective with the origin at the bottom front and the second axis going back to the "
       "upper left. The vertices (1, 0, 0) and (0, 1, 0) are crosses, and the edges at them are thin and grey. A "
       "shaded triangle joins them to the top vertex (0, 0, 1) above the origin. Thick arrows run from (0, 0, 1) to "
       "(1, 0, 1) and on to (1, 1, 1), and from (0, 1, 1) and (1, 1, 0) to (1, 1, 1). One more arrow runs down from "
       "(0, 0, 1) to the origin.")


@figure("g26-fltc-graph", size=(3.0, 2.9), alt=ALT)
def graph(c):
    c.view(-1.35, 1.8, -0.3, 1.7)
    c.region([screen(s) for s in S] + [screen(V0)], color="accent", edge="accent")
    for p, q in EDGES:
        gone = p in S or q in S
        c.segment(screen(p), screen(q), color="light" if gone else "muted", width=0.5)
    for a, b in UP + DOWN:
        c.arrow(screen(a), screen(b), color="ink", width=1.5)
    for v in VERTS:
        if v in S:
            x, y = screen(v)
            d = 0.06
            c.segment((x - d, y - d), (x + d, y + d), color="ink", width=1.1)
            c.segment((x - d, y + d), (x + d, y - d), color="ink", width=1.1)
        else:
            c.point(screen(v), r=1.6)
    names = {(0, 0, 0): ("(0,0,0)", "below left"), (1, 0, 0): ("(1,0,0)", "below right"),
             (0, 1, 0): ("(0,1,0)", "left"), (0, 0, 1): ("(0,0,1)", 190), (1, 1, 1): ("(1,1,1)", "above right")}
    for v, (t, where) in names.items():
        c.label(screen(v), t, pos=where, gap=3.5)
