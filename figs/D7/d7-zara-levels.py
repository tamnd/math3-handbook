"""D7, Chapter 3, fig:zara-levels. The step of the proof for k = 4, i = 3, j = 1, and the growth of the levels in W_3(5).

The method: panel (a) has a cycle F with 8 vertices and a chord between the levels 3 and 4, and two tree paths from the
level 1. The program checks that the path P and the tree paths are a cycle of length 8. Panel (b): the program builds the
graph of the points of F_5^3 and the lines with a direction (1, z, z^2), and counts the levels from a point.
"""

import math
from itertools import product

from mhb.figlib import FULL, figure

P5 = 5
ADJ = {}
for x in product(range(P5), repeat=3):
    for z in range(P5):
        line = ("line", z, (x[1] - z * x[0]) % P5, (x[2] - z * z * x[0]) % P5)
        ADJ.setdefault(x, []).append(line)
        ADJ.setdefault(line, []).append(x)
assert len(ADJ) == 250 and all(len(s) == 5 for s in ADJ.values())
DIST, QUEUE = {(0, 0, 0): 0}, [(0, 0, 0)]
for v in QUEUE:
    for w in ADJ[v]:
        if w not in DIST:
            DIST[w] = DIST[v] + 1
            QUEUE.append(w)
SIZE = [list(DIST.values()).count(i) for i in range(max(DIST.values()) + 1)]
assert SIZE == [1, 5, 20, 80, 100, 40, 4]

LEVEL = {"x": 0, "y": 1, "z": 2, "w": 2, "a2": 3, "a": 3, "d": 3, "b": 3, "c1": 4, "c2": 4, "c3": 4, "c4": 4}
Y = {"x": 1.5, "y": 1.5, "z": 2.5, "w": 0.5, "a2": 3.0, "a": 2.0, "d": 1.0, "b": 0.0, "c4": 2.5, "c1": 1.5, "c2": 0.5,
     "c3": -0.5}
CYC = ["a", "c1", "d", "c2", "b", "c3", "a2", "c4"]
CHORD = ("d", "c4")
PATH = ["a", "c1", "d", "c2", "b"]
UP = [("a", "z"), ("z", "y"), ("b", "w"), ("w", "y")]
TREE = UP + [("a2", "z"), ("d", "w"), ("x", "y")]
EDGES = [(CYC[i], CYC[(i + 1) % 8]) for i in range(8)] + [CHORD]
assert all(abs(LEVEL[u] - LEVEL[v]) == 1 for u, v in EDGES + TREE)
LOOP = list(zip(PATH, PATH[1:])) + UP
assert len(LOOP) == 8 and all(sum(v in e for e in LOOP) == 2 for v in {v for e in LOOP for v in e})

ALT = ("Two panels. First, a tree with the root x and the levels 1 to 4 from left to right. The vertex y in level 1 has two "
       "children, one of them z. Below z is the vertex a, below the other child is b, both in level 3. A thick path of "
       "length 4 between the levels 3 and 4 joins a to b, and it closes a cycle of length 8 with the tree paths to y. "
       "Second, the numbers 1, 5, 20, 80, 100, 40, 4 of vertices in the levels 0 to 6, on a logarithmic scale, with a "
       "dashed line through 5, 20 and 80.")


@figure("d7-zara-levels", size=(FULL, 2.6), panels=2, aspect="auto", alt=ALT)
def levels(a, b):
    pos = {v: (LEVEL[v] * 1.0, Y[v]) for v in LEVEL}
    for i in range(1, 5):
        a.rounded_rect(i - 0.27, -0.95, i + 0.27, 3.45, 0.25, color="light", width=0.7)
        a.label((i, 3.8), f"V_{i}", pos="center", size="footnotesize", color="muted")
    for u, v in EDGES:
        a.segment(pos[u], pos[v], color="muted", width=0.7)
    for u, v in TREE:
        a.segment(pos[u], pos[v], color="series2", width=1.6 if (u, v) in UP else 0.8)
    for u, v in zip(PATH, PATH[1:]):
        a.segment(pos[u], pos[v], color="series1", width=2.2)
    for v, p in pos.items():
        a.point(p, r=2.2)
    for v, where in (("x", "below"), ("y", "below"), ("z", "above"), ("a", "below"), ("b", "below")):
        a.label(pos[v], v, pos=where, size="footnotesize")
    a.label((4.05, 1.0), "P", pos="right", size="footnotesize", color="series1")

    def lg(t):
        return math.log10(t)

    b.axes(0, 6.6, 0, 2.5, xlabel="i", ylabel=r"\lvert V_i \rvert", xticks=[1, 2, 3, 4, 5, 6], yticks=[0, 1, 2],
           yticklabels=["1", "10", "100"], zero="0")
    b.segment((1, lg(5)), (3.9, lg(5) + 2.9 * lg(4)), color="series2", dash="dashed", width=0.9)
    b.curve([(i, lg(s)) for i, s in enumerate(SIZE)], color="series1", width=0.8)
    for i, s in enumerate(SIZE):
        b.point((i, lg(s)), color="series1", r=2.0)
        if i:
            b.label((i, lg(s)), str(s), pos={1: "below right", 2: "below right", 3: "below right", 4: "above right"}.get(
                i, "above right"), size="scriptsize")
