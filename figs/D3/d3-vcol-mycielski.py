"""D3, Chapter 5, fig:vcol-mycielski. The Mycielski graph M(C5) in layers, with the coloring of the proof.

The bottom row holds v1..v5 of the 5-cycle (the edge v5 v1 is the arc below), the middle row the copies u1..u5, with
u_i joined to the cycle neighbours of v_i, and the top the hub w, joined to every u_i. The coloring gives v_i a proper
3-coloring of C5, u_i the color of v_i, and w the new color 4. The method: the program builds M(C5), checks that the
coloring is proper, and checks that u_i has the same neighbours as v_i in the bottom row.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "D1"))
from d1color import adjacency, proper, vertex  # noqa: E402

from mhb.figlib import WIDE, figure, style  # noqa: E402

N = 5
CYC = [(i, (i + 1) % N) for i in range(N)]
EDGES = CYC + [(N + i, (i + 1) % N) for i in range(N)] + [(N + i, (i - 1) % N) for i in range(N)]
EDGES += [(N + i, 2 * N) for i in range(N)]
ADJ = adjacency(range(2 * N + 1), EDGES)
assert all(ADJ[N + i] - {2 * N} == ADJ[i] & set(range(N)) for i in range(N))
COL = {i: [1, 2, 1, 2, 3][i] for i in range(N)}
COL.update({N + i: COL[i] for i in range(N)})
COL[2 * N] = 4
assert proper(EDGES, COL)

DX = 0.75
POS = {i: (DX * i, 0.0) for i in range(N)}
POS.update({N + i: (DX * i, 1.0) for i in range(N)})
POS[2 * N] = (DX * 2, 1.9)

ALT = ("Three rows. The bottom row is a path of five disks v1 to v5 colored 1, 2, 1, 2, 3, with an arc below from v5 "
       "back to v1. The middle row has five disks u1 to u5 with the same colors; each u_i has edges down to the two "
       "neighbours of v_i. The top disk w of color 4 is joined to all five disks of the middle row.")


@figure("d3-vcol-mycielski", size=(WIDE * 0.75, 2.2), alt=ALT)
def mycielski(c):
    for u, v in EDGES:
        if (u, v) == (N - 1, 0):
            p, q = POS[0], POS[N - 1]
            pts = [(p[0] + (q[0] - p[0]) * t / 40, -0.45 * math.sin(math.pi * t / 40)) for t in range(41)]
            c.path(pts, width=style.VECTOR)
        else:
            c.segment(POS[u], POS[v], width=style.VECTOR if max(u, v) < 2 * N else style.CTRL,
                      color="ink" if max(u, v) < 2 * N else "muted")
    for v, p in POS.items():
        vertex(c, p, COL[v], r=0.13)
    for i in range(N):
        c.label(POS[i], f"v_{i + 1}", pos="below right", gap=6)
        side = "above left" if i <= N // 2 else "above right"
        c.label(POS[N + i], f"u_{i + 1}", pos="left" if i == 0 else ("right" if i == N - 1 else side), gap=7)
    c.label(POS[2 * N], "w", pos="above", gap=7)
