"""P1, Chapter 12, fig:random-walk-graph. The random walk on a graph spends time at each vertex in proportion to its
degree.

Panel (a): the graph of ex:markov-graph-walk, with 6 vertices and 8 edges; the number at each vertex is its degree.
The walk moves to a neighbour chosen uniformly at random. Panel (b): the fraction of time at each vertex in 10^5
steps from vertex 0 (bars), drawn with numpy's default generator and the seed 1906 (a draw u uniform on 0 to 11
picks the neighbour u mod deg(v), which is uniform since 12 is a multiple of 2, 3 and 4), against the stationary law
deg(v)/16 of prop:detailed-balance-stationary (dashes). The program checks that deg/16 is stationary, that the walk
is reversible with respect to it, and that each fraction is within 0.005 of deg(v)/16.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

EDGES = [(0, 1), (0, 2), (1, 2), (2, 3), (2, 4), (3, 4), (3, 5), (4, 5)]
V = 6
ADJ = [[w for e in EDGES for w in e if v in e and w != v] for v in range(V)]
DEG = np.array([len(a) for a in ADJ])
assert list(DEG) == [2, 2, 4, 3, 3, 2] and DEG.sum() == 2 * len(EDGES) == 16
P = np.zeros((V, V))
for v in range(V):
    for w in ADJ[v]:
        P[v, w] = 1 / DEG[v]
PI = DEG / DEG.sum()
assert np.allclose(PI @ P, PI)
assert np.allclose(PI[:, None] * P, (PI[:, None] * P).T)
STEPS = 100_000
RNG = np.random.default_rng(1906)
x, count = 0, np.zeros(V)
for u in RNG.integers(0, 12, STEPS):
    x = ADJ[x][u % DEG[x]]
    count[x] += 1
FRAC = count / STEPS
assert np.abs(FRAC - PI).max() < 0.005, FRAC
POS = [(0.0, 1.2), (0.0, -0.2), (1.3, 0.5), (2.7, 1.2), (2.7, -0.2), (4.0, 0.5)]
ALT = ("Two panels. (a) A graph of six numbered dots and eight lines; dot 2 has four lines, dots 3 and 4 have three, "
       "and the others two. (b) Six bars of the time spent at each vertex, each next to a dash at its degree over 16; "
       "the bars reach the dashes.")


@figure("p1-random-walk-graph", size=(FULL, 2.0), panels=2, share=False, aspect="auto", ratios=(1.2, 1), alt=ALT)
def graph_walk(a, b):
    a.aspect = "equal"
    for v, w in EDGES:
        a.segment(POS[v], POS[w], color="muted", width=style.VECTOR)
    side = ["above", "below", "above", "above", "below", "above"]
    dside = ["left", "left", "below", "above right", "below right", "right"]
    for v in range(V):
        a.point(POS[v], color="accent", r=2.6)
        a.label(POS[v], rf"{v}", pos=side[v], size="footnotesize")
        a.label(POS[v], rf"{DEG[v]}", pos=dside[v], color="muted", size="footnotesize")
    a.caption = "vertices in black, degrees in grey"
    b.axes(-0.6, V - 0.4, 0, 0.3, xlabel="", ylabel="", xticks=[], yticks=[0.125, 0.25], origin=(-0.6, 0), zero="",
           over=0.0)
    for v in range(V):
        b.region([(v - 0.3, 0), (v - 0.3, FRAC[v]), (v + 0.3, FRAC[v]), (v + 0.3, 0)], color="accent", k=0.45)
        b.segment((v - 0.4, PI[v]), (v + 0.4, PI[v]), color="ink", width=style.VECTOR, dash="dashed")
        b.text((v, -0.01), str(v), pos="below", size="footnotesize")
    b.caption = r"time at each vertex, $10^5$ steps"
