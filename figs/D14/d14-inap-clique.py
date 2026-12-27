"""D14, Chapter 12, fig:inap-clique. The graph of the clauses x or y, not y or z, not x or z."""

import math
from itertools import combinations, product

from mhb.figlib import figure

CLAUSES = [("xy", lambda x, y: x or y, r"x \vee y"), ("yz", lambda y, z: not y or z, r"\bar y \vee z"),
           ("xz", lambda x, z: not x or z, r"\bar x \vee z")]
NODES = [(k, dict(zip(names, bits))) for k, (names, ok, _) in enumerate(CLAUSES)
         for bits in product((0, 1), repeat=2) if ok(*bits)]


def fits(p, q):
    return p[0] != q[0] and all(p[1][n] == q[1][n] for n in p[1] if n in q[1])


EDGES = [(i, j) for i, j in combinations(range(len(NODES)), 2) if fits(NODES[i], NODES[j])]
TRIANGLES = [t for t in combinations(range(len(NODES)), 3) if all(e in EDGES for e in combinations(t, 2))]
GOOD = {"x": 1, "y": 0, "z": 1}
HEAVY = [t for t in TRIANGLES if all(NODES[i][1][n] == GOOD[n] for i in t for n in NODES[i][1])]
assert len(NODES) == 9 and len(EDGES) == 13 and len(TRIANGLES) == 3 and len(HEAVY) == 1

ALT = ("Nine points in three groups of three, one group for each clause: x or y at the top, not y or z at the lower "
       "right, not x or z at the lower left. Each point has two bits, the values of the two variables of its "
       "clause. A light rectangle lies behind each group. Thirteen lines join points of different groups. A heavy coloured triangle joins the points xy = 10, "
       "yz = 01 and xz = 11.")

R, STEP = 1.95, 1.0
ANGLE = [90, -30, 210]


@figure("d14-inap-clique", size=(4.0, 2.75), alt=ALT)
def clique(c):
    place = []
    for k in range(3):
        a = math.radians(ANGLE[k])
        out, side = (math.cos(a), math.sin(a)), (math.sin(a), -math.cos(a))
        mine = [n for n in NODES if n[0] == k]
        for j, _ in enumerate(mine):
            s = (j - 1) * STEP
            place.append(((R * out[0] + s * side[0], R * out[1] + s * side[1]), out))
        corners = [(R + 0.72, -1.4), (R + 0.72, 1.4), (R - 0.22, 1.4), (R - 0.22, -1.4)]
        c.region([(f * out[0] + s * side[0], f * out[1] + s * side[1]) for f, s in corners], color="ink", k=0.93)
        far = R + 1.05 if k == 0 else R + 1.5
        c.label((far * out[0], far * out[1]), CLAUSES[k][2], pos="center", size="small")
    heavy = set(combinations(HEAVY[0], 2))
    for e in sorted(EDGES, key=lambda e: e in heavy):
        p, q = place[e[0]][0], place[e[1]][0]
        c.segment(p, q, color="accent" if e in heavy else "muted", width=2.2 if e in heavy else 0.7)
    for i, ((p, out), (k, bits)) in enumerate(zip(place, NODES)):
        c.point(p, color="accent" if i in HEAVY[0] else "ink", r=3.0 if i in HEAVY[0] else 2.4)
        names = CLAUSES[k][0]
        words = "".join(str(bits[n]) for n in names)
        c.label((p[0] + 0.42 * out[0], p[1] + 0.36 * out[1]), words, pos="center", size="footnotesize",
                color="accent" if i in HEAVY[0] else "ink")
