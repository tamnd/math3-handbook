"""D3, Chapter 3, fig:fctr-walecki. Walecki's decomposition of K_7 into three Hamiltonian cycles.

The vertices 0, ..., 5 sit on a hexagon and the vertex 6 inside it, off the center, so that no diameter passes
through it. Cycle i is 6, then the zigzag i, i+1, i-1,
i+2, i-2, i+3 (mod 6), then back to 6. The same construction is Walecki in examples/D3/factors. The method: the
program checks that each cycle is Hamiltonian, that the three cycles use each of the 21 edges once, and that the
chords of cycle i inside the hexagon are the ones with a + b = 2i or 2i + 1 mod 6.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import complete, edge, key, ring  # noqa: E402

from mhb.figlib import FULL, figure, style  # noqa: E402

K = 3
CYCLES = []
for i in range(K):
    c = [2 * K, i]
    for j in range(1, K):
        c += [(i + j) % (2 * K), (i - j) % (2 * K)]
    CYCLES.append(c + [(i + K) % (2 * K)])
ECYC = [[key((c[j], c[(j + 1) % len(c)])) for j in range(len(c))] for c in CYCLES]
assert all(sorted(c) == list(range(2 * K + 1)) for c in CYCLES)
assert sorted(e for es in ECYC for e in es) == sorted(key(e) for e in complete(2 * K + 1))
assert all((a + b) % (2 * K) in (2 * i, 2 * i + 1) for i, es in enumerate(ECYC) for a, b in es if b < 2 * K)

ALT = ("Three copies of a hexagon of dots 0 to 5 with a dot 6 inside, a little right of "
       "the center. In each copy one Hamiltonian cycle is "
       "thick in its own color: from the dot 6 to a dot i, a zigzag of parallel chords across the hexagon, and back "
       "to the dot 6. The other lines are light grey.")


@figure("d3-fctr-walecki", size=(FULL * 0.85, 1.8), alt=ALT)
def walecki(c):
    for i, es in enumerate(ECYC):
        pos = dict(enumerate(ring(6, 1.0, cx=2.6 * i))) | {6: (2.6 * i + 0.33, 0.0)}
        for e in complete(7):
            if key(e) not in es:
                edge(c, pos[e[0]], pos[e[1]], color="light")
        for u, v in es:
            edge(c, pos[u], pos[v], color=f"series{i + 1}", width=style.CURVE * 1.6)
        for v, p in pos.items():
            c.point(p, str(v), pos=("right", "below left", "below")[i] if v == 6 else "auto", r=2.4)
