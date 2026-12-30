"""C13, Chapter 1, fig:mcin-bumps. The proof of Bakhvalov's bound for d = 2 and n = 8 nodes, uniform from numpy's
generator with the seed 8. The least k with k^2 >= 2n is k = 4, so the square has 16 cells of side 1/4. On each cell
with no node inside sits the tent max(0, h - |x - c|_inf), h = 1/8, drawn by its level squares at the heights h/3
and 2h/3, of half sides 2h/3 and h/3. Checked: k = 4; at least 8 cells are empty; no node lies in an empty cell, so
the sum of the tents is 0 at every node; the integral of the sum is |J|/384."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

import numpy as np  # noqa: E402

N, D = 8, 2
K = next(k for k in range(1, 10) if k ** D >= 2 * N)
H = 1 / (2 * K)
NODES = np.random.default_rng(8).random((N, D))
FULLCELLS = {(int(x * K), int(y * K)) for x, y in NODES}
EMPTY = [(i, j) for i in range(K) for j in range(K) if (i, j) not in FULLCELLS]
CENTRES = [((i + 0.5) / K, (j + 0.5) / K) for i, j in EMPTY]


def tents(p):
    return max(max(0.0, H - max(abs(p[0] - c[0]), abs(p[1] - c[1]))) for c in CENTRES)


assert K == 4 and len(EMPTY) >= K ** D - N
assert all(tents(p) == 0 for p in NODES)
INTEGRAL = len(EMPTY) * 2 ** D * H ** (D + 1) / (D + 1)
assert abs(INTEGRAL - len(EMPTY) / 384) < 1e-15

ALT = (f"A unit square cut by a 4 by 4 grid into 16 cells, with 8 black dots. {len(EMPTY)} cells contain no dot, "
       f"and each of them shows two nested shaded squares around its centre, the level lines of a tent. The cells "
       f"with dots are blank.")


@figure("c13-mcin-bumps", size=(2.9, 2.9), alt=ALT)
def draw(c):
    for t in range(K + 1):
        c.segment((t / K, 0), (t / K, 1), color="muted", width=style.CONSTR)
        c.segment((0, t / K), (1, t / K), color="muted", width=style.CONSTR)
    for cx, cy in CENTRES:
        for r, k in ((H, 0.85), (2 * H / 3, 0.65), (H / 3, 0.4)):
            c.region([(cx - r, cy - r), (cx + r, cy - r), (cx + r, cy + r), (cx - r, cy + r)], color="accent", k=k)
    c.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink")
    for p in NODES:
        c.point(tuple(p), color="ink", r=1.9)
