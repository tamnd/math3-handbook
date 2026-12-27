"""F8, Chapter 9, fig:frai-forest. Two forests over {a, b} whose union has a cycle of length 5.

The program checks that both graphs are forests that agree on {a, b} (no edge there), and that their union over
{a, b} has the cycle a x b w y a of length 5 and no shorter cycle.
"""

from itertools import combinations

from mhb.figlib import FULL, figure

F1 = {("a", "x"), ("x", "b")}                  # a path of length 2 from a to b
F2 = {("a", "y"), ("y", "w"), ("w", "b")}      # a path of length 3 from a to b
UNION = F1 | F2


def vertices(edges):
    return {v for e in edges for v in e}


def components(edges):
    comp = {v: v for v in vertices(edges)}

    def root(v):
        while comp[v] != v:
            v = comp[v]
        return v
    for x, y in edges:
        comp[root(x)] = root(y)
    return len({root(v) for v in comp})


def forest(edges):
    return len(edges) == len(vertices(edges)) - components(edges)


def has_cycle_of(edges, k):
    adj = {frozenset(e) for e in edges}
    for vs in combinations(sorted(vertices(edges)), k):
        start, rest = vs[0], vs[1:]
        from itertools import permutations
        for p in permutations(rest):
            cyc = (start,) + p
            if all(frozenset((cyc[i], cyc[(i + 1) % k])) in adj for i in range(k)):
                return True
    return False


assert forest(F1) and forest(F2) and ("a", "b") not in UNION
assert has_cycle_of(UNION, 5) and not any(has_cycle_of(UNION, k) for k in (3, 4))

ALT = ("Left: a path from a through x to b. Middle: a path from a through y and w to b. Right: the five vertices a, "
       "x, b, w, y with dashed edges that form a cycle of length 5.")


@figure("f8-frai-forest", size=(FULL * 0.85, 1.7), alt=ALT)
def forests(c):
    def graph(ox, pos, edges, dash):
        for p, q in sorted(edges):
            c.segment((ox + pos[p][0], pos[p][1]), (ox + pos[q][0], pos[q][1]), color="ink", width=0.8, dash=dash)
        for v, p in pos.items():
            c.point((ox + p[0], p[1]), r=2.2, color="accent" if v in "ab" else "ink")
            c.label((ox + p[0], p[1]), v, pos=LAB[v], size="small", gap=3)

    LAB = {"a": "left", "b": "right", "x": "above", "y": "below", "w": "below"}
    a, b = (0, 0), (1.4, 0)
    graph(0, {"a": a, "b": b, "x": (0.7, 0.75)}, F1, "solid")
    graph(2.5, {"a": a, "b": b, "y": (0.3, -0.75), "w": (1.1, -0.75)}, F2, "solid")
    graph(5.0, {"a": a, "b": b, "x": (0.7, 0.75), "y": (0.3, -0.75), "w": (1.1, -0.75)}, UNION, "dashed")
