"""D1, Chapter 10, fig:dirac-rotation. The rotation step in the proof of Dirac's theorem.

A longest path v_1, ..., v_k lies on a line. The vertex v_1 is adjacent to v_{i+1} and v_k is adjacent to v_i. The
cycle v_1, ..., v_i, v_k, v_{k-1}, ..., v_{i+1}, v_1 uses all vertices of the path: it drops the edge v_i v_{i+1}
(dashed) and adds the two arcs. The method: the program builds the cycle from the path and checks that it visits each
of the k = 8 vertices once and uses only edges of the path and the two arcs.
"""

import math

from mhb.figlib import WIDE, figure, style

K, I = 8, 4  # the path v_1 ... v_8, and the edges v_1 v_5 and v_4 v_8
X = {j: (j - 1) * 0.6 for j in range(1, K + 1)}
CYC = list(range(1, I + 1)) + list(range(K, I, -1))
assert sorted(CYC) == list(range(1, K + 1))
NAMES = {1: "v_1", 2: "v_2", I: "v_i", I + 1: "v_{i+1}", K - 1: "v_{k-1}", K: "v_k"}


def arc(c, a, b, up):
    x0, x1 = X[a], X[b]
    cx, r = (x0 + x1) / 2, (x1 - x0) / 2
    s = 1 if up else -1
    pts = [(cx - r * math.cos(t), s * 0.55 * r * math.sin(t)) for t in [math.pi * j / 40 for j in range(41)]]
    c.curve(pts, color="accent", width=style.CURVE + 0.4)


ALT = ("Eight dots on a horizontal line, joined in order by a path v_1 to v_k. An arc above the line joins v_1 to "
       "v_{i+1}, and an arc below joins v_i to v_k. The edge between v_i and v_{i+1} is dashed. The arcs and the "
       "other path edges, in colour, form one cycle through all eight dots.")


@figure("d1-dirac-rotation", size=(WIDE * 0.8, 1.35), alt=ALT)
def rotation(c):
    for j in range(1, K):
        if j == I:
            c.segment((X[j], 0), (X[j + 1], 0), color="muted", width=style.CTRL, dash="dashed")
        else:
            c.segment((X[j], 0), (X[j + 1], 0), color="accent", width=style.CURVE + 0.4)
    arc(c, 1, I + 1, True)
    arc(c, I, K, False)
    for j in range(1, K + 1):
        c.point((X[j], 0), NAMES.get(j), pos="below" if j in (1, 2, I + 1, K - 1) else "above", r=2.0)
