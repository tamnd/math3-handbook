"""D1, Chapter 10, fig:walk-trail-path. One graph with a walk, a trail and a path.

The graph is the ladder with 6 vertices: two squares 1-2-5-6 and 2-3-4-5 that share the edge 25. The walk
1, 2, 5, 2, 3 uses the edge 25 twice; the trail 6, 1, 2, 3, 4, 5, 2 uses no edge twice but visits 2 twice; the path
6, 5, 4, 3 visits no vertex twice. The used edges are in the accent colour, with the steps that use them written next
to them. The method: the program checks that each list is a walk of the graph and has the claimed property.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from graphkit import graph_plot, key  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

POS = {1: (0.0, 0.0), 2: (1.0, 0.0), 3: (2.0, 0.0), 4: (2.0, 1.0), 5: (1.0, 1.0), 6: (0.0, 1.0)}
EDGES = [(1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 1), (2, 5)]
E = {key(e) for e in EDGES}
WALK, TRAIL, PATH = [1, 2, 5, 2, 3], [6, 1, 2, 3, 4, 5, 2], [6, 5, 4, 3]


def steps(w):
    out = {}
    for i in range(1, len(w)):
        k = key((w[i - 1], w[i]))
        assert k in E
        out.setdefault(k, []).append(i)
    return out


assert any(len(s) > 1 for s in steps(WALK).values())
assert all(len(s) == 1 for s in steps(TRAIL).values()) and len(set(TRAIL)) < len(TRAIL)
assert len(set(PATH)) == len(PATH)
LP = {1: "below", 2: "below", 3: "below", 4: "above", 5: "above", 6: "above"}
LAB = {v: str(v) for v in POS}
SIDE = {(1, 2): "below", (2, 3): "below", (3, 4): "right", (4, 5): "above", (5, 6): "above", (1, 6): "left",
        (2, 5): "right"}

ALT = ("Three copies of a graph with six dots: 1, 2, 3 in a bottom row, 6, 5, 4 in a top row, with the edges of two "
       "squares side by side and the middle edge 2-5. Left, a walk 1, 2, 5, 2, 3: the middle edge carries the steps 2 "
       "and 3. Middle, a trail 6, 1, 2, 3, 4, 5, 2 with the steps 1 to 6. Right, a path 6, 5, 4, 3 with the steps 1 "
       "to 3.")


@figure("d1-walk-trail-path", size=(FULL, 1.25), panels=3, alt=ALT)
def walks(a, b, c):
    for cv, w, name in ((a, WALK, "a walk"), (b, TRAIL, "a trail"), (c, PATH, "a path")):
        st = steps(w)
        graph_plot(cv, POS, EDGES, labels=LAB, lpos=LP, accent=list(st))
        for k, s in st.items():
            p, q = POS[k[0]], POS[k[1]]
            cv.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), ", ".join(map(str, s)), pos=SIDE[k], color="accent",
                     size="footnotesize")
        cv.caption = name
