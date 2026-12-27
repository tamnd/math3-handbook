"""F8, Chapter 12, fig:stbl-good. The table of a graph with four classes of 10 vertices, and the table of a half graph.

The program computes both tables from the definitions. It checks for which e the classes, the set of all 40 vertices and the
sets of rows of the half graph are e-good: the share of the smaller side is at most 1/10, 9/40, and at least 1/3.
"""

import random
from fractions import Fraction as F

from mhb.figlib import FULL, figure, tint

N = 40
CLASS = [v // 10 for v in range(N)]
EDGE = {(u, v) for u in range(N) for v in range(N) if u != v and CLASS[u] == CLASS[v]}
HALF = {(i, j) for i in range(N) for j in range(N) if i < j}


def worst(A, others, edge):
    """The largest share of the smaller side, over all vertices. A is e-good exactly if this number is less than e."""
    out = F(0)
    for v in others:
        k = sum((a, v) in edge for a in A)
        out = max(out, F(min(k, len(A) - k), len(A)))
    return out


assert all(worst([v for v in range(N) if CLASS[v] == c], range(N), EDGE) == F(1, 10) for c in range(4))
assert worst(range(N), range(N), EDGE) == F(9, 40)
assert worst(range(20), range(N), EDGE) == F(9, 20)
rng = random.Random(1)
for _ in range(300):
    A = rng.sample(range(N), rng.randint(2, N))
    assert worst(A, range(N), HALF) >= F(1, 3)

ALT = ("Two square tables. The left one has four full blocks of ten by ten cells along the diagonal, with empty cells on "
       "the diagonal itself, and all other cells are empty. In the right one the cells above the diagonal are full and "
       "form a staircase with forty steps.")


@figure("f8-stbl-good", size=(FULL * 0.85, 2.35), alt=ALT)
def good(c):
    s, col = 0.1, tint("accent", 0.35)
    S = N * s
    for k in range(4):
        x = k * S / 4
        c.polygon([(x, -x), (x + S / 4, -x), (x + S / 4, -x - S / 4), (x, -x - S / 4)], fill=col, color=col, width=0.1)
    for v in range(N):
        assert (v, v) not in EDGE
        c.polygon([(v * s, -v * s), ((v + 1) * s, -v * s), ((v + 1) * s, -(v + 1) * s), (v * s, -(v + 1) * s)], fill="white",
                  color="white", width=0.1)
    ox, path = 5.6, []
    for i in range(N):
        first = min((j for j in range(N) if (i, j) in HALF), default=N)
        path += [(ox + first * s, -i * s), (ox + first * s, -(i + 1) * s)]
    c.polygon([(ox + S, 0), *path], fill=col, color=col, width=0.1)
    for x in (0.0, ox):
        c.polygon([(x, 0), (x + S, 0), (x + S, -S), (x, -S)], color="ink", width=0.6)
    for k in (1, 2, 3):
        c.segment((k * S / 4, 0), (k * S / 4, -S), color="muted", width=0.4)
        c.segment((0, -k * S / 4), (S, -k * S / 4), color="muted", width=0.4)
    c.text((S / 2, 0.3), "four classes of 10 vertices", size="footnotesize")
    c.text((5.6 + S / 2, 0.3), "half graph", size="footnotesize")
    c.label((5.6 - 0.3, -S / 2), "a_i", pos="center", size="small")
    c.label((5.6 + S / 2, -S - 0.3), "b_j", pos="center", size="small")
