"""D3, Chapter 4, fig:ham-crossing. The crossing argument in the proof of Ore's theorem.

A Hamiltonian path v_1, ..., v_9 lies on a line. The arcs above join v_1 to its neighbours, the arcs below join v_9
to its neighbours. The method: the program forms the sets A = {i : v_1 v_{i+1} is an edge} and B = {i : v_i v_9 is an
edge}, checks that |A| + |B| = deg v_1 + deg v_9 = 9 > 8, finds the common index i = 4, and draws the two edges of
the new cycle in the accent color and the dashed edge v_4 v_5 that the cycle leaves out.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import edge  # noqa: E402

from mhb.figlib import WIDE, figure, style  # noqa: E402

N = 9
N1 = [2, 3, 5, 7, 8]          # the neighbours of v_1
NN = [8, 6, 4, 3]             # the neighbours of v_9
A = {j - 1 for j in N1}
B = set(NN)
assert len(A) + len(B) == 9 > N - 1 and A | B <= set(range(1, N))
assert A & B == {4, 6}
I = 4
X = {k: (k - 1) * 0.55 for k in range(1, N + 1)}

ALT = ("Nine dots v1 to v9 on a line form a path. Four arcs above the line join v1 to v3, v5, v7 and v8, and three "
       "arcs below join v9 to v3, v4 and v6. The arc from v1 to v5 and the arc from v4 to v9 are colored, and the "
       "segment from v4 to v5 is dashed.")


def bow(c, a, b, up, color, width):
    xa, xb = X[a], X[b]
    h = 0.12 + 0.09 * abs(b - a)
    pts = [(xa + (xb - xa) * t / 30, (1 if up else -1) * h * 4 * (t / 30) * (1 - t / 30)) for t in range(31)]
    c.path(pts, color=color, width=width)


@figure("d3-ham-crossing", size=(WIDE * 0.85, 1.5), alt=ALT)
def crossing(c):
    for k in range(1, N):
        if k == I:
            edge(c, (X[k], 0), (X[k + 1], 0), color="muted", width=style.CTRL, dash="dashed")
        else:
            edge(c, (X[k], 0), (X[k + 1], 0), color="accent", width=style.CURVE * 1.5)
    for j in N1:
        if j > 2:
            bow(c, 1, j, True, "accent" if j == I + 1 else "light", style.CURVE * 1.5 if j == I + 1 else style.VECTOR)
    for j in NN:
        if j < N - 1:
            bow(c, j, N, False, "accent" if j == I else "light", style.CURVE * 1.5 if j == I else style.VECTOR)
    for k in range(1, N + 1):
        c.point((X[k], 0), f"v_{k}", pos="below" if k not in (1, N) else ("left" if k == 1 else "right"), r=2.2)
