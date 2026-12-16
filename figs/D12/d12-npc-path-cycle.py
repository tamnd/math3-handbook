"""D12, Chapter 11, fig:npc-path-cycle. A new vertex turns the Hamiltonian path problem into the cycle problem.

G has the vertices 0, ..., 4 and the edges 01, 12, 23, 34, 13. Vertex 0 has degree 1, so G has no Hamiltonian cycle,
but 0, 1, 2, 3, 4 is a Hamiltonian path. The program adds the vertex z joined to all five vertices, and checks by a
search of all orders that G has a Hamiltonian path, that G has no Hamiltonian cycle, and that the new graph has the
Hamiltonian cycle z, 0, 1, 2, 3, 4, z, as prop:npc-path-cycle says.
"""

from itertools import permutations

from mhb.figlib import FULL, figure, style, tint

V = [0, 1, 2, 3, 4]
G = {frozenset(e) for e in [(0, 1), (1, 2), (2, 3), (3, 4), (1, 3)]}
H = G | {frozenset(("z", v)) for v in V}
PATH = [0, 1, 2, 3, 4]


def is_path(edges, order, cycle):
    pairs = list(zip(order, order[1:])) + ([(order[-1], order[0])] if cycle else [])
    return all(frozenset(p) in edges for p in pairs)


assert is_path(G, PATH, False) and not any(is_path(G, p, True) for p in permutations(V))
assert is_path(H, ["z"] + PATH, True)
POS = {0: (0.0, 0.0), 1: (0.8, 0.0), 2: (1.6, 0.0), 3: (2.4, 0.0), 4: (3.2, 0.0), "z": (1.6, 1.05)}
CYCLE = {frozenset(p) for p in zip(PATH, PATH[1:])} | {frozenset(("z", 0)), frozenset(("z", 4))}

ALT = ("The vertices 0, 1, 2, 3, 4 lie on a line, with the edges 01, 12, 23, 34 and the arc 13 of G. The "
       "Hamiltonian path 0, 1, 2, 3, 4 is in the accent colour. A new vertex z above the line is joined to all five "
       "vertices by dashed edges; the edges z0 and z4 are in the accent colour and close the path into the "
       "Hamiltonian cycle z, 0, 1, 2, 3, 4, z.")


@figure("d12-npc-path-cycle", size=(FULL * 0.7, 1.7), alt=ALT)
def path_cycle(c):
    for e in sorted(H, key=lambda e: sorted(map(str, e))):
        u, v = sorted(e, key=str)
        hot = e in CYCLE
        new = "z" in e
        if e == frozenset((1, 3)):
            c.path([POS[1], (1.6, -0.45), POS[3]], color="muted", width=style.CTRL, smooth=True)
            continue
        c.segment(POS[u], POS[v], color="accent" if hot else "muted", width=style.CURVE if hot else style.CTRL,
                  dash="dashed" if new else "solid")
    for v, p in POS.items():
        hot = v == "z"
        c.circle(p, 0.13, color="accent" if hot else "ink", width=style.CTRL,
                 fill=tint("accent", 0.75) if hot else "white")
        c.label(p, str(v), pos="center", size="scriptsize")
