"""D13, Chapter 8, fig:mtd-exchange. Two spanning trees of the grid graph with the vertices 00, 10, 20 (bottom
row) and 01, 11, 21 (top row) and seven edges. B1 = {00-10, 10-20, 01-11, 00-01, 20-21},
B2 = {10-20, 01-11, 11-21, 00-01, 10-11}, e = 00-10, f = 10-11. Checked: B1 and B2 are spanning trees, e is in B1
and not in B2, f is in B2 and not in B1, (B1 - e) + f and (B2 - f) + e are spanning trees, f lies on the cycle of
B2 + e, and f joins the two parts of B1 - e."""

from mhb.figlib import figure

V = ["00", "10", "20", "01", "11", "21"]
E = [("00", "10"), ("10", "20"), ("01", "11"), ("11", "21"), ("00", "01"), ("10", "11"), ("20", "21")]
B1 = {("00", "10"), ("10", "20"), ("01", "11"), ("00", "01"), ("20", "21")}
B2 = {("10", "20"), ("01", "11"), ("11", "21"), ("00", "01"), ("10", "11")}
e, f = ("00", "10"), ("10", "11")


def components(edges):
    parent = {v: v for v in V}

    def find(v):
        while parent[v] != v:
            v = parent[v]
        return v
    acyclic = True
    for u, v in edges:
        ru, rv = find(u), find(v)
        if ru == rv:
            acyclic = False
        parent[ru] = rv
    groups = {}
    for v in V:
        groups.setdefault(find(v), set()).add(v)
    return acyclic, list(groups.values())


def tree(edges):
    acyclic, comps = components(edges)
    return acyclic and len(comps) == 1 and len(edges) == len(V) - 1


assert all(x in E for x in B1 | B2)
assert tree(B1) and tree(B2) and e in B1 - B2 and f in B2 - B1
assert tree((B1 - {e}) | {f}) and tree((B2 - {f}) | {e})
_, parts = components(B1 - {e})
assert len(parts) == 2 and not any(f[0] in p and f[1] in p for p in parts)
assert not components(B2 | {e})[0] and components((B2 | {e}) - {f})[0]

POS = {v: (float(v[0]), float(v[1])) for v in V}

ALT = ("Four panels, each the same grid of six vertices in two rows of three, with seven edges: four horizontal and "
       "three vertical. The thick edges form a spanning tree. (a) The tree B1: the bottom row, the top left edge, "
       "and the left and right vertical edges; the bottom left edge is labelled e. (b) The tree B2: the bottom right "
       "edge, the top row, the left vertical edge and the middle vertical edge, labelled f. (c) B1 without e and "
       "with f: e is dashed and f is thick. (d) B2 without f and with e: f is dashed and e is thick.")

PANELS = [
    (B1, None, e, r"$B_1$"),
    (B2, None, f, r"$B_2$"),
    ((B1 - {e}) | {f}, e, f, r"$B_1 - e + f$"),
    ((B2 - {f}) | {e}, f, e, r"$B_2 - f + e$"),
]


@figure("d13-mtd-exchange", size=(5.0, 1.25), panels=4, aspect="equal", alt=ALT)
def exchange(*cs):
    for c, (thick, gone, mark, cap) in zip(cs, PANELS):
        c.view(-0.25, 2.25, -0.4, 1.15)
        for x in E:
            p, q = POS[x[0]], POS[x[1]]
            if x == gone:
                c.segment(p, q, color="muted", width=0.8, dash="dashed")
            elif x in thick:
                c.segment(p, q, color="accent", width=1.8)
            else:
                c.segment(p, q, color="light", width=0.6)
        for x, name in ((e, "e"), (f, "f")):
            if x in (gone, mark):
                p, q = POS[x[0]], POS[x[1]]
                mid = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
                c.label(mid, name, pos="below" if x == e else "right", gap=2.5)
        for v in V:
            c.point(POS[v], r=1.8)
        c.caption = cap
