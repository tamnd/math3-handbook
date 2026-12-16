"""D3, Chapter 12, fig:kur-dmp. The test of Demoucron, Malgrange and Pertuiset on the cube.

The cube has the vertices 0..7 (3-bit numbers, adjacent when they differ in one bit), drawn as the outer square
0, 1, 3, 2 and the inner square 4, 5, 7, 6. (a) H is the outer square, bold; the one fragment is the inner square
with its four spokes, with the attachments 0, 1, 2, 3, so both faces of H are admissible, and the algorithm takes the
inside. (b) After the path 0, 4, 5, 1 the faces of H are the outside, the quadrilateral 0, 4, 5, 1 and the hexagon
0, 4, 5, 1, 3, 2; the fragment left is {6, 7} with its five edges and the attachments 2, 3, 4, 5, and only the
hexagon is admissible. (c) The whole cube. The method: the program finds the fragments as the components of G - V(H)
and the edges of G outside H, finds their attachments and checks which faces contain them.
"""

import os
import sys
from itertools import combinations

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import adjacency, components, edge, key  # noqa: E402

from mhb.figlib import figure, style  # noqa: E402

G = [(u, v) for u, v in combinations(range(8), 2) if bin(u ^ v).count("1") == 1]
POS = {v: ((0.5 if v & 4 else 1.0) * (2 * (v & 1) - 1), (0.5 if v & 4 else 1.0) * (2 * ((v >> 1) & 1) - 1))
       for v in range(8)}


def frags(h_edges):
    hv = {v for e in h_edges for v in e}
    he = {key(e) for e in h_edges}
    adj = adjacency(8, G)
    out = [{key(e)} for e in G if key(e) not in he and set(e) <= hv]
    for comp in components(adj, gone=hv):
        out.append({key(e) for e in G if (e[0] in comp or e[1] in comp)})
    return [(es, {v for e in es for v in e} & hv) for es in out]


def admissible(att, faces):
    return [f for f in faces if att <= set(f)]


H1 = [(0, 1), (1, 3), (3, 2), (2, 0)]
F1 = [[0, 1, 3, 2], [0, 1, 3, 2]]
(f1,) = frags(H1)
assert f1[1] == {0, 1, 2, 3} and len(admissible(f1[1], F1)) == 2
H2 = H1 + [(0, 4), (4, 5), (5, 1)]
F2 = [[0, 1, 3, 2], [0, 4, 5, 1], [0, 4, 5, 1, 3, 2]]
(f2,) = frags(H2)
assert f2[1] == {2, 3, 4, 5} and len(f2[0]) == 5 and admissible(f2[1], F2) == [[0, 4, 5, 1, 3, 2]]

ALT = ("Three copies of the cube drawn as a square inside a square. (a) The outer square is bold and the rest is "
       "dashed. (b) The outer square and the path from the lower left corner through the two lower inner vertices "
       "to the lower right corner are bold; the six-sided face above the path is shaded. (c) The whole cube in bold.")


@figure("d3-kur-dmp", size=(5.0, 1.8), panels=3, alt=ALT)
def dmp(a, b, c):
    for cv, h in ((a, H1), (b, H2), (c, G)):
        hk = {key(e) for e in h}
        if cv is b:
            cv.region([POS[v] for v in F2[2]], color="accent")
        for e in G:
            if key(e) in hk:
                edge(cv, POS[e[0]], POS[e[1]], width=style.CURVE * 1.5)
            else:
                edge(cv, POS[e[0]], POS[e[1]], color="muted", width=style.VECTOR, dash="dashed")
        for v, p in POS.items():
            cv.point(p, r=2.2)
