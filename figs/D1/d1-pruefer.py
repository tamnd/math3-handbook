"""D1, Chapter 11, fig:pruefer. The Prüfer code of a tree with 8 vertices, step by step.

Each frame shows the tree that is left before a step. The smallest leaf is hollow and its edge is in the accent colour;
the step removes the leaf and writes its neighbour. Under each frame stands the code written so far. The last frame
is the edge 78 that is left. The method: the program runs the encoding, checks the code 6, 4, 6, 8, 4, 8, checks that
each vertex v occurs deg(v) - 1 times, and checks that decoding gives the tree back.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from graphkit import graph_plot, key  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

POS = {1: (0.0, 1.0), 6: (0.5, 0.6), 3: (0.0, 0.2), 4: (1.1, 0.6), 2: (1.1, 1.15), 8: (1.7, 0.6), 5: (2.2, 1.0),
       7: (2.2, 0.2)}
EDGES = [(1, 6), (2, 4), (3, 6), (4, 6), (4, 8), (5, 8), (7, 8)]
LP = {1: "left", 2: "above", 3: "left", 4: "below", 5: "right", 6: "below", 7: "right", 8: "above"}
DEG = {v: sum(v in e for e in EDGES) for v in POS}


def encode(edges):
    edges = [tuple(e) for e in edges]
    frames, code = [], []
    while len(edges) > 1:
        verts = {v for e in edges for v in e}
        leaf = min(v for v in verts if sum(v in e for e in edges) == 1)
        e = next(e for e in edges if leaf in e)
        frames.append((list(edges), leaf, e, list(code)))
        code.append(e[0] if e[1] == leaf else e[1])
        edges.remove(e)
    frames.append((list(edges), None, None, list(code)))
    return code, frames


def decode(code, verts):
    deg = {v: 1 for v in verts}
    for v in code:
        deg[v] += 1
    out = []
    for v in code:
        leaf = min(u for u in verts if deg[u] == 1)
        out.append(key((leaf, v)))
        deg[leaf] -= 1
        deg[v] -= 1
    out.append(key(tuple(u for u in verts if deg[u] == 1)))
    return out


CODE, FRAMES = encode(EDGES)
assert CODE == [6, 4, 6, 8, 4, 8]
assert all(CODE.count(v) == DEG[v] - 1 for v in POS)
assert sorted(decode(CODE, sorted(POS))) == sorted(key(e) for e in EDGES)
assert len(FRAMES) == 7

ALT = ("Seven small drawings of a tree with the vertices 1 to 8, in a row of four and a row of three. In each "
       "drawing but the last, the smallest leaf is hollow and its edge is coloured, and the leaves removed earlier "
       "are gone. Under the drawings the code grows: empty, then 6, then 6, 4, and so on up to 6, 4, 6, 8, 4, 8. The "
       "last drawing is the single edge from 7 to 8.")


@figure("d1-pruefer", size=(WIDE, 2.4), alt=ALT)
def pruefer(c):
    for k, (edges, leaf, e, code) in enumerate(FRAMES):
        dx, dy = 3.0 * (k % 4), -1.75 * (k // 4)
        verts = {v for ed in edges for v in ed}
        at = {v: (POS[v][0] + dx, POS[v][1] + dy) for v in verts}
        graph_plot(c, at, edges, labels={v: str(v) for v in verts}, lpos=LP, accent=[e] if e else [],
                   hollow={leaf} if leaf else set(), size="footnotesize")
        text = "(" + ", ".join(map(str, code)) + ")"
        c.label((dx + 1.1, dy - 0.3), text, pos="center", color="muted", size="footnotesize")
