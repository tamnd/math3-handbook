"""D7, Chapter 1, fig:tstb-majorization. The construction that splits a graph with 9 vertices and no K_4 into three
parts.

The program checks that the graph has no K_4. Then it does the construction: in the graph that is left it takes the
vertex x_i of largest degree (the first one, if there are more), and V_i is x_i with all its non-neighbors. It checks
the degrees and the sizes in the caption, and that the last part has no edge.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from tstbkit import R, capsule, has_clique, nbrs, row  # noqa: E402

from mhb.figlib import FULL, figure, style  # noqa: E402

V = ["x1", "u", "v", "x2", "p", "q", "x3", "s", "z"]
EDGES = [("x1", w) for w in ("x2", "p", "q", "x3", "s", "z")]
EDGES += [("u", w) for w in ("v", "x2", "x3", "s", "z")]
EDGES += [("v", w) for w in ("q", "x3", "s", "z")]
EDGES += [("x2", w) for w in ("x3", "s", "z")]
EDGES += [("p", "q"), ("p", "x3"), ("q", "s"), ("q", "z")]
assert len(V) == 9 and len(EDGES) == 22 and not has_clique(V, EDGES, 4)

NB = nbrs(V, EDGES)
STEPS = []   # (x, U_{i-1}, V_i, degree of x)
left = list(V)
while left:
    deg = {v: len(NB[v] & set(left)) for v in left}
    x = max(left, key=lambda v: deg[v])
    part = [v for v in left if v == x or v not in NB[x]]
    STEPS.append((x, left, part, deg[x]))
    left = [v for v in left if v in NB[x]]
assert [(x, d, len(p)) for x, _, p, d in STEPS] == [("x1", 6, 3), ("x2", 3, 3), ("x3", 0, 3)]
assert max(len(NB[v]) for v in V if v != "x1") == 5

POS = dict(zip(["u", "x1", "v"], row((0.0, 1.0), 3, 0.55)))
POS.update(zip(["x2", "p", "q"], row((-1.0, -0.55), 3, 0.5, -60)))
POS.update(zip(["x3", "s", "z"], row((1.0, -0.55), 3, 0.5, 60)))
ENDS = [("u", "v"), ("x2", "q"), ("x3", "z")]

ALT = ("Three pictures of the same nine dots, three at the top, three at the lower left and three at the lower right. "
       "First all lines are drawn, a large dot x1 is at the top and the top three are shaded. Then the top three are "
       "gone, a large dot x2 is at the left and the left three are shaded. Last only the right three are left, "
       "shaded, with the large dot x3 and no lines.")


@figure("d7-tstb-majorization", size=(FULL, 2.0), panels=3, alt=ALT)
def majorization(*cs):
    for k, c in enumerate(cs):
        c.view(-1.75, 1.75, -1.45, 1.6)
        x, left, part, _ = STEPS[k]
        e = ENDS[k]
        assert {e[0], e[1], x} <= set(part)
        for j in range(k):
            f = ENDS[j]
            c.path(capsule(POS[f[0]], POS[f[1]], 0.27), color="light", width=style.CTRL, closed=True)
            c.label(POS[STEPS[j][0]], f"V_{j + 1}", pos="center", color="muted")
        c.region(capsule(POS[e[0]], POS[e[1]], 0.27), color="accent", k=0.78)
        for u, v in EDGES:
            if u in left and v in left:
                inside = u in part and v in part
                c.segment(POS[u], POS[v], color="ink" if inside else "muted", width=1.2 if inside else style.CTRL)
        for v in left:
            c.point(POS[v], r=3.8 if v == x else 2.0, color="accent" if v == x else "ink")
        c.label([(0, 1.27), POS["x2"], POS["x3"]][k], f"x_{k + 1}", pos=["above", "above left", "below left"][k],
                gap=[1.0, 7.0, 7.0][k])
        c.caption = "(" + "abc"[k] + ")"
