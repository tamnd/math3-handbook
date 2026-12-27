"""D3, Chapter 4, fig:ham-petersen. The case of four spokes in the proof that the Petersen graph is not Hamiltonian.

The outer cycle is u_0, ..., u_4, the inner vertices v_0, ..., v_4 have v_i adjacent to v_{i+2}, and the spokes are
u_i v_i. If a Hamiltonian cycle misses the spoke u_0 v_0 only, the colored edges are forced, and five of them form the
cycle u_0 u_1 v_1 v_4 u_4, which closes too early. The method: the program builds the Petersen graph, checks by a full
search that it has no Hamiltonian cycle, and derives the forced edges with the rule that a vertex with two chosen
edges loses its other edges and a vertex with two edges left must use both.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import adjacency, edge, key, ring  # noqa: E402

from mhb.figlib import WIDE, figure, style  # noqa: E402

U, V = list(range(5)), list(range(5, 10))
EDGES = [(i, (i + 1) % 5) for i in U] + [(5 + i, 5 + (i + 2) % 5) for i in U] + [(i, 5 + i) for i in U]
ADJ = adjacency(10, EDGES)


def hamiltonian():
    def go(path, seen):
        if len(path) == 10:
            return path[0] in ADJ[path[-1]]
        return any(go(path + [w], seen | {w}) for w in ADJ[path[-1]] if w not in seen)

    return go([0], {0})


assert not hamiltonian()

# The forcing: start with the four spokes in, the spoke u0 v0 out.
IN = {key((i, 5 + i)) for i in range(1, 5)}
OUT = {key((0, 5))}
changed = True
while changed:
    changed = False
    for v in range(10):
        es = [key((v, w)) for w in ADJ[v]]
        chosen = [e for e in es if e in IN]
        free = [e for e in es if e not in IN and e not in OUT]
        if len(chosen) == 2 and free:
            OUT |= set(free)
            changed = True
        elif len(chosen) + len(free) == 2 and free:
            IN |= set(free)
            changed = True
SHORT = [key(e) for e in [(0, 1), (1, 6), (6, 9), (9, 4), (4, 0)]]
assert set(SHORT) <= IN and all(sum(v in e for e in IN) <= 2 for v in range(10))
POS = dict(enumerate(ring(5, 1.0) + ring(5, 0.5)))
NAMES = {v: (f"u_{v}" if v < 5 else f"v_{v - 5}") for v in range(10)}

ALT = ("The Petersen graph: an outer pentagon u0 to u4, an inner five-pointed star v0 to v4 and five spokes. The "
       "spoke from u0 to v0 and four more edges are dashed. Colored edges form a cycle of five edges through u0, u1, "
       "v1, v4 and u4, and thick black edges form a second one through v0, v2, u2, u3 and v3.")


@figure("d3-ham-petersen", size=(WIDE * 0.45, 2.0), alt=ALT)
def petersen_case(c):
    for e in EDGES:
        k = key(e)
        p, q = POS[e[0]], POS[e[1]]
        if k in SHORT:
            edge(c, p, q, color="accent", width=style.CURVE * 1.8)
        elif k in IN:
            edge(c, p, q, color="ink", width=style.CURVE * 1.3)
        else:
            edge(c, p, q, color="muted", width=style.CTRL, dash="dashed")
    for v, p in POS.items():
        c.point(p, NAMES[v], pos="auto", r=2.2)
