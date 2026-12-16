"""D3, Chapter 9, fig:dig-camion. A strong tournament on six vertices with a Hamiltonian cycle.

The cycle 0 -> 1 -> ... -> 5 -> 0 is thick. The other arcs: i -> i + 2 (mod 6) for all i, and 0 -> 3, 1 -> 4, 2 -> 5.
The method: the program checks that the fifteen arcs form a tournament, that it is strong, that the thick arcs form a
Hamiltonian cycle, and that there are nine thin arcs.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from digkit import arc, dot, is_strong, is_tournament, ring  # noqa: E402

from mhb.figlib import figure, style  # noqa: E402

N = 6
CYCLE = [(i, (i + 1) % N) for i in range(N)]
THIN = [(i, (i + 2) % N) for i in range(N)] + [(0, 3), (1, 4), (2, 5)]
ARCS = CYCLE + THIN
assert is_tournament(ARCS, range(N)) and is_strong(ARCS, range(N)) and len(THIN) == 9
assert sorted(u for u, _ in CYCLE) == list(range(N)) and sorted(v for _, v in CYCLE) == list(range(N))
POS = ring(N, 1.0, start=90.0)

ALT = ("Six dots 0 to 5 on a regular hexagon. Thick colored arrows go around the hexagon from 0 to 1 to 2 and on back "
       "to 0. Thin arrows join every two dots that are not neighbours on the hexagon.")


@figure("d3-dig-camion", size=(2.4, 2.3), alt=ALT)
def camion(c):
    for u, v in THIN:
        arc(c, POS[u], POS[v], gap=0.12)
    for u, v in CYCLE:
        arc(c, POS[u], POS[v], color="series1", width=style.CURVE * 1.4, gap=0.12)
    for i, p in enumerate(POS):
        dot(c, p, label=str(i), pos=90.0 + 60.0 * i)
