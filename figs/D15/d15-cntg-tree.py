"""D15, Chapter 10, fig:cntg-tree. The tree of self-reducibility of the matchings of C_4 (ex:cntg-c4-tree).

The program builds the tree by the rule of ex:cntg-self-reducible: a graph with no vertices is a leaf; otherwise the
children of H are H - v and H - v - u for the neighbours u of the least vertex v, the second with the edge vu added
to the matching. It counts the matchings of each node by listing sets of edges and checks that each count is the sum
of the counts of the children. It checks that the root has the children of counts 3, 2, 2, that there are 7 leaves,
that the matchings at the leaves are the 7 matchings of C_4, each once, and that the depth is 4.
"""

import itertools

from mhb.figlib import FULL, figure, style

C4 = [(1, 2), (2, 3), (3, 4), (4, 1)]
POS = {1: (0.0, 0.42), 2: (0.42, 0.42), 3: (0.42, 0.0), 4: (0.0, 0.0)}


def count(vs):
    es = [e for e in C4 if e[0] in vs and e[1] in vs]
    n = 0
    for k in range(len(es) + 1):
        for sub in itertools.combinations(es, k):
            seen = [v for e in sub for v in e]
            n += len(seen) == len(set(seen))
    return n


def build(vs, matching, depth, label, out):
    node = {"vs": vs, "m": matching, "depth": depth, "label": label, "kids": [], "f": count(vs)}
    out.append(node)
    if vs:
        v = min(vs)
        node["kids"].append(build(vs - {v}, matching, depth + 1, None, out))
        for e in C4:
            if v in e:
                u = e[0] + e[1] - v
                if u in vs:
                    node["kids"].append(build(vs - {v, u}, matching | {e}, depth + 1, e, out))
    return node


NODES = []
ROOT = build(frozenset({1, 2, 3, 4}), frozenset(), 0, None, NODES)
LEAVES = [n for n in NODES if not n["kids"]]
assert ROOT["f"] == 7 and [k["f"] for k in ROOT["kids"]] == [3, 2, 2]
assert all(n["f"] == sum(k["f"] for k in n["kids"]) for n in NODES if n["kids"])
assert len(LEAVES) == 7 and len({l["m"] for l in LEAVES}) == 7
assert max(n["depth"] for n in NODES) == 4
ALL = {frozenset(s) for k in range(3) for s in itertools.combinations(C4, k)
       if len({v for e in s for v in e}) == 2 * len(s)}
assert {l["m"] for l in LEAVES} == ALL

DX, DY = 1.05, 1.0


def place(node, nxt=[0]):
    if not node["kids"]:
        node["x"] = nxt[0] * DX
        nxt[0] += 1
    else:
        for k in node["kids"]:
            place(k)
        node["x"] = sum(k["x"] for k in node["kids"]) / len(node["kids"])
    node["y"] = -node["depth"] * DY


place(ROOT)


def name(e):
    return f"{e[0]}{e[1]}"


ALT = ("A tree drawn from the top down, with five levels. The root at the top is a small picture of the cycle on the "
       "vertices 1, 2, 3, 4, with the count 7. Each node is a small picture of the graph that is left, with the "
       "removed vertices as hollow grey dots, and its number of matchings. The root has three children: the path "
       "2, 3, 4 with the count 3, reached by removing vertex 1; the edge 34 with the count 2, reached by the step "
       "labelled 12; and the edge 23 with the count 2, reached by the step labelled 41. The tree continues down in "
       "the same way to 7 leaves, the graphs with no vertices. Under each leaf is its matching: the empty set, "
       "{34}, {23}, {12}, {12, 34}, {41} and {23, 41}. The longest path from the root to a leaf has 4 steps.")


def mini(c, node):
    cx, cy = node["x"], node["y"]
    p = {v: (cx - 0.21 + x, cy - 0.21 + y) for v, (x, y) in POS.items()}
    if not node["vs"]:
        c.point((cx, cy), r=1.8, color="series1")
        ms = sorted(name(e) for e in node["m"])
        c.label((cx, cy), r"\{" + ", ".join(ms) + r"\}" if ms else r"\emptyset", pos="below",
                size="footnotesize", gap=4)
        return
    for e in C4:
        if e[0] in node["vs"] and e[1] in node["vs"]:
            c.segment(p[e[0]], p[e[1]], width=style.VECTOR)
    for v in (1, 2, 3, 4):
        if v in node["vs"]:
            c.point(p[v], r=1.3)
        else:
            c.point(p[v], r=1.1, color="light", hollow=True)
    c.label((cx + 0.21, cy), str(node["f"]), pos="right", size="footnotesize", gap=3, color="series1")


@figure("d15-cntg-tree", size=(0.95 * FULL, 3.3), alt=ALT)
def draw(c):
    for n in NODES:
        for k in n["kids"]:
            a = (n["x"], n["y"] - 0.3)
            b = (k["x"], k["y"] + (0.3 if k["vs"] else 0.08))
            c.segment(a, b, color="muted", width=style.CTRL)
            if k["label"]:
                mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
                c.label(mid, name(k["label"]), pos="right" if b[0] >= a[0] else "left", size="scriptsize",
                        gap=2.5, halo=True)
    for n in NODES:
        mini(c, n)
    if c is not None:
        c.label((ROOT["x"] - 0.21, ROOT["y"] + 0.21), "1", pos=135, size="scriptsize", gap=1.5)
        c.label((ROOT["x"] + 0.21, ROOT["y"] + 0.21), "2", pos=45, size="scriptsize", gap=1.5)
        c.label((ROOT["x"] + 0.21, ROOT["y"] - 0.21), "3", pos="right", size="scriptsize", gap=1.5)
        c.label((ROOT["x"] - 0.21, ROOT["y"] - 0.21), "4", pos="left", size="scriptsize", gap=1.5)
