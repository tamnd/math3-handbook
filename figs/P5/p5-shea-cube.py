"""P5, Chapter 3, fig:shea-cube. The cube graph with one of its 35 independent sets.

The vertices are the numbers 0 to 7, and two of them are joined if they differ in one bit. The program counts all
independent sets, checks the drawn one, and checks Kahn's bound.
"""

import numpy as np

from mhb.figlib import FULL, figure

EDGES = [(v, v | 1 << i) for v in range(8) for i in range(3) if not v >> i & 1]
COUNT = sum(all(not (s >> u & 1 and s >> v & 1) for u, v in EDGES) for s in range(256))
assert len(EDGES) == 12 and COUNT == 35 and COUNT <= 15 ** (4 / 3) and np.isclose(15 ** (4 / 3), 36.99, atol=5e-3)
CHOSEN = {0, 7}
assert all(not {u, v} <= CHOSEN for u, v in EDGES)

ALT = ("The cube drawn as a small square inside a large square, with four edges between them. Four vertices are circles "
       "and four are squares, and each edge joins a circle and a square. One circle and the square opposite to it are "
       "filled.")

PLACE = {0: (0, 0), 1: (3, 0), 3: (3, 3), 2: (0, 3), 4: (0.95, 0.95), 5: (2.05, 0.95), 7: (2.05, 2.05), 6: (0.95, 2.05)}


@figure("p5-shea-cube", size=(0.6 * FULL, 2.2), alt=ALT)
def cube(c):
    for u, v in EDGES:
        c.segment(PLACE[u], PLACE[v], color="ink", width=0.8)
    for v, (x, y) in PLACE.items():
        color = "accent" if v in CHOSEN else "white"
        if bin(v).count("1") % 2 == 0:
            c.circle((x, y), 0.15, fill=color, color="ink", width=0.9)
        else:
            c.polygon([(x - 0.14, y - 0.14), (x + 0.14, y - 0.14), (x + 0.14, y + 0.14), (x - 0.14, y + 0.14)],
                      fill=color, color="ink", width=0.9)
