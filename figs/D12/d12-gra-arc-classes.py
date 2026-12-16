"""D12, Chapter 6, fig:gra-arc-classes. The search forest of the running example with the four classes of arcs.

The graph has the vertices a to h and the arcs ab, ac, bc, bd, ca, de, ef, fd, gh, hg, he, with the lists in
alphabetical order. The program runs the depth-first search, classifies each arc by the times and the parents as in
sec:gra-dfs (tree: v found along it; back: v an ancestor of u; forward: v a later descendant; cross: the rest), and
checks the classes stated in the text. Tree arcs are solid and black, back arcs dashed in the accent colour, the forward
arc dotted and the cross arc grey. Each vertex carries d/f.
"""

import math

from mhb.figlib import FULL, figure, style

V = "abcdefgh"
ARCS = ["ab", "ac", "bc", "bd", "ca", "de", "ef", "fd", "gh", "hg", "he"]
OUT = {v: sorted(a[1] for a in ARCS if a[0] == v) for v in V}


def dfs():
    d, f, parent, t = {}, {}, {}, 0

    def visit(u):
        nonlocal t
        t += 1
        d[u] = t
        for v in OUT[u]:
            if v not in d:
                parent[v] = u
                visit(v)
        t += 1
        f[u] = t

    for u in V:
        if u not in d:
            parent[u] = None
            visit(u)
    return d, f, parent


D, F, PARENT = dfs()


def kind(u, v):
    if PARENT[v] == u:
        return "tree"
    if D[v] <= D[u] and F[u] <= F[v]:
        return "back"
    if D[u] < D[v] and F[v] < F[u]:
        return "forward"
    return "cross"


CLASS = {a: kind(*a) for a in ARCS}
assert sorted(a for a in ARCS if CLASS[a] == "tree") == ["ab", "bc", "bd", "de", "ef", "gh"]
assert sorted(a for a in ARCS if CLASS[a] == "back") == ["ca", "fd", "hg"]
assert [a for a in ARCS if CLASS[a] == "forward"] == ["ac"] and [a for a in ARCS if CLASS[a] == "cross"] == ["he"]

ALT = ("Two trees. The first has the root a with the child b; b has the children c and d; d has the child e, and e the "
       "child f. The second has the root g with the child h. Solid black arrows are the tree arcs. Dashed accent arrows "
       "go back from c to a, from f to d and from h to g. A dotted arrow goes from a down to c, and a grey arrow goes "
       "across from h to e. Each vertex is labelled with its discovery and finish times, as 1/12 at a.")

R = 0.22
POS = {"a": (0, 0), "b": (0, -1.1), "c": (-1.0, -2.2), "d": (1.0, -2.2), "e": (1.0, -3.3), "f": (1.0, -4.4),
       "g": (3.4, 0), "h": (3.4, -1.1)}
BEND = {"ac": -0.3, "fd": 0.3, "hg": 0.25}   # curved arcs: the bulge as a fraction of the length, + to the left
STYLE = {"tree": ("ink", "solid"), "back": ("accent", "dashed"), "forward": ("ink", "dotted"),
         "cross": ("muted", "solid")}
SIDE = {"a": "right", "b": "right", "c": "left", "d": "right", "e": "right", "f": "right", "g": "right",
        "h": "right"}


def bent(p, q, h, n=40):
    """Points of the quadratic curve from p to q bulging h times the length to the left, cut off at the circles."""
    (x0, y0), (x1, y1) = p, q
    cx, cy = (x0 + x1) / 2 - 2 * h * (y1 - y0), (y0 + y1) / 2 + 2 * h * (x1 - x0)
    pts = []
    for i in range(n + 1):
        t = i / n
        x = (1 - t) ** 2 * x0 + 2 * t * (1 - t) * cx + t * t * x1
        y = (1 - t) ** 2 * y0 + 2 * t * (1 - t) * cy + t * t * y1
        if math.dist((x, y), p) > R + 0.04 and math.dist((x, y), q) > R + 0.04:
            pts.append((x, y))
    return pts


@figure("d12-gra-arc-classes", size=(FULL * 0.6, 2.9), alt=ALT)
def arc_classes(c):
    for a in ARCS:
        col, dash = STYLE[CLASS[a]]
        wid = style.CURVE if CLASS[a] == "back" else style.CTRL
        c.path(bent(POS[a[0]], POS[a[1]], BEND.get(a, 0.0)), color=col, width=wid, dash=dash, arrow="->",
               smooth=True)
    for v, p in POS.items():
        c.circle(p, R, color="ink", width=style.CTRL, fill="white")
        c.label(p, v, pos="center", size="footnotesize")
        c.label(p, rf"{D[v]}/{F[v]}", pos=SIDE[v], size="scriptsize", gap=9)
