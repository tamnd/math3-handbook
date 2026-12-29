"""F10, Chapter 7, fig:gmor-tensor. The realization of graphs does not keep products.

Left: the graph with the vertices 1, 2, 3, 4 and the edges 1 -> 2, 2 -> 3 and 4 -> 4 (a loop), and its realization.
Right: the square [0, 1] x [0, 1], the product of two copies of the realization of y(E), an interval. The product
graph y(E) x y(E) has the vertices (u, v) with u, v in {s, t} and one edge (1_E, 1_E) from (s, s) to (t, t). The
program counts components with a union-find: two for the graph on the left, three for the product graph. For the
square it joins the neighbours of a 21 x 21 grid and finds one component.
"""

from itertools import product

from mhb.figlib import FULL, figure, tint


def components(vertices, edges):
    parent = {v: v for v in vertices}

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    for s, t in edges:
        parent[find(s)] = find(t)
    return len({find(v) for v in vertices})


LEFT_V = [1, 2, 3, 4]
LEFT_E = [(1, 2), (2, 3), (4, 4)]
assert components(LEFT_V, LEFT_E) == 2

PROD_V = list(product("st", repeat=2))
PROD_E = [(("s", "s"), ("t", "t"))]                      # the edge (1_E, 1_E): source (s, s), target (t, t)
assert components(PROD_V, PROD_E) == 3

N = 21
GRID = list(product(range(N), repeat=2))
GRID_E = [((i, j), (i + 1, j)) for i in range(N - 1) for j in range(N)] + \
         [((i, j), (i, j + 1)) for i in range(N) for j in range(N - 1)]
assert components(GRID, GRID_E) == 1

ALT = ("Two panels. In the first, four dots: dots 1, 2 and 3 are joined by two segments into one path, and dot 4 "
       "has a small loop. In the second, a shaded unit square. Its diagonal from the corner s s to the corner t t "
       "is thick, and the two other corners s t and t s are marked by dots.")


@figure("f10-gmor-tensor", size=(FULL * 0.85, 1.9), panels=2, share=False, alt=ALT)
def tensor(a, b):
    a.view(-0.4, 3.6, -0.6, 1.4)
    pos = {1: (0.0, 0.0), 2: (1.0, 0.8), 3: (2.0, 0.0), 4: (3.0, 0.8)}
    for s, t in LEFT_E:
        if s != t:
            a.segment(pos[s], pos[t], color="accent", width=1.4)
    a.circle((3.0, 0.5), 0.3, color="accent", width=1.4)
    for v, p in pos.items():
        a.point(p, label=str(v), pos="below" if v != 4 else "above", gap=4)
    a.caption = f"{components(LEFT_V, LEFT_E)} components"
    b.view(-0.5, 1.5, -0.4, 1.3)
    b.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], fill=tint("accent", 0.88), color="muted", width=0.6)
    b.segment((0, 0), (1, 1), color="accent", width=2.0)
    for (u, v) in PROD_V:
        p = (0.0 if u == "s" else 1.0, 0.0 if v == "s" else 1.0)
        b.point(p, color="accent", label=f"({u}, {v})", pos="left" if u == "s" else "right", gap=4,
                size="footnotesize")
    b.caption = f"{components(PROD_V, PROD_E)} components in a connected square"
