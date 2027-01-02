"""D15, Chapter 12, fig:jsv-split. The map (x, F) -> (phi, H) of lem:jsv-split on K_{4,4}.

The rows are u, r_1, r_2, r_3 and the columns c_1, v, c_3, c_4. The near-perfect matching x has the holes u and v,
and F is perfect. The program finds the components of x + F (symmetric difference), checks that they are the path
O = u c_1 r_1 v and one cycle of length 4, and that phi = x + O is perfect and H = F + O has the holes u and v.
It checks that x and F together have the same edges as phi and H together (as multisets), and that the inverse
map, which takes the component of phi + H at u, gives back (x, F). It also checks on K_{3,3} that the map is
injective on all pairs (x, F) with x in M(u, v), for all nine pairs (u, v).
"""

import itertools

from mhb.figlib import FULL, figure, style


def sym(a, b):
    return set(a) ^ set(b)


def component(edges, start):
    """The vertices and edges of the component of the graph `edges` at the vertex start."""
    seen, todo, comp = {start}, [start], set()
    while todo:
        p = todo.pop()
        for e in edges:
            if p in (("r", e[0]), ("c", e[1])):
                comp.add(e)
                for q in (("r", e[0]), ("c", e[1])):
                    if q not in seen:
                        seen.add(q)
                        todo.append(q)
    return comp


def split(x, f, u):
    o = component(sym(x, f), ("r", u))
    return sym(x, o), sym(f, o), o


def covered(m, n):
    return {i for i, _ in m} == set(range(n)) and {j for _, j in m} == set(range(n)) and len(m) == n


X = {(1, 0), (2, 2), (3, 3)}
F = {(0, 0), (1, 1), (2, 3), (3, 2)}
PHI, H, O = split(X, F, 0)
assert O == {(0, 0), (1, 0), (1, 1)}
assert sym(X, F) - O == {(2, 2), (3, 2), (3, 3), (2, 3)}
assert covered(PHI, 4) and {i for i, _ in H} == {1, 2, 3} and {j for _, j in H} == {0, 2, 3}
assert sorted(list(X) + list(F)) == sorted(list(PHI) + list(H))
O2 = component(sym(PHI, H), ("r", 0))
assert (sym(PHI, O2), sym(H, O2)) == (X, F)

for u in range(3):
    for v in range(3):
        rows = [i for i in range(3) if i != u]
        cols = [j for j in range(3) if j != v]
        near = [set(zip(rows, p)) for p in itertools.permutations(cols)]
        perfect = [set(zip(range(3), p)) for p in itertools.permutations(range(3))]
        images = set()
        for x in near:
            for f in perfect:
                phi, h, _ = split(x, f, u)
                assert covered(phi, 3)
                images.add((frozenset(phi), frozenset(h)))
        assert len(images) == len(near) * len(perfect)

RN = ["u", "r_1", "r_2", "r_3"]
CN = ["c_1", "v", "c_3", "c_4"]


def pr(ox, i):
    return (ox + 0.8 * i, 1.2)


def pc(ox, j):
    return (ox + 0.8 * j, 0.0)


def panel(c, ox, solid, dashed, holes):
    for i, j in sorted(solid):
        thick = (i, j) in O
        c.segment(pr(ox, i), pc(ox, j), color="series2", width=style.CURVE * (2.0 if thick else 1.2))
    for i, j in sorted(dashed):
        thick = (i, j) in O
        c.segment(pr(ox, i), pc(ox, j), color="series1", width=style.CURVE * (2.0 if thick else 1.2),
                  dash="dashed")
    for k in range(4):
        c.point(pr(ox, k), r=2.0, hollow=("r", k) in holes)
        c.label(pr(ox, k), RN[k], pos="above", size="scriptsize", gap=3.5)
        c.point(pc(ox, k), r=2.0, hollow=("c", k) in holes)
        c.label(pc(ox, k), CN[k], pos="below", size="scriptsize", gap=3.5)


ALT = ("Two drawings of the same eight vertices, the rows u, r_1, r_2, r_3 in a top line and the columns c_1, v, "
       "c_3, c_4 in a bottom line, with an arrow from the left drawing to the right one. Left: the solid edges of "
       "x join r_1 to c_1, r_2 to c_3 and r_3 to c_4, and the dashed edges of F join u to c_1, r_1 to v, r_2 to "
       "c_4 and r_3 to c_3. The three edges of the path O from u through c_1 and r_1 to v are drawn thicker. The "
       "vertices u and v are open circles, the holes of x. Right: the solid edges of phi join u to c_1, r_1 to v, "
       "r_2 to c_3 and r_3 to c_4, and the dashed edges of H join r_1 to c_1, r_2 to c_4 and r_3 to c_3. The "
       "edges on the path O have changed sides, and the cycle on r_2, c_3, r_3, c_4 has not changed.")


@figure("d15-jsv-split", size=(0.95 * FULL, 1.7), alt=ALT)
def draw(c):
    panel(c, 0.0, X, F, {("r", 0), ("c", 1)})
    panel(c, 4.6, PHI, H, set())
    c.arrow((2.8, 0.6), (4.2, 0.6), color="ink", width=style.VECTOR)
    c.label((3.5, 0.6), r"(x, F) \mapsto (\varphi, H)", pos="above", size="scriptsize", gap=3.0)
