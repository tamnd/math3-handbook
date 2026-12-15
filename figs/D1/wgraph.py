"""The weighted graph of D1, Chapter 11, shared by fig:cut-property and fig:kruskal-steps.

Seven vertices a to g and eleven edges with the different weights 1 to 11. Kruskal's algorithm takes eg, cf, ad, de,
ab and ac, of total weight 22.
"""

POS = {"a": (0.0, 1.0), "b": (0.0, 0.0), "c": (1.4, 1.5), "d": (1.4, 0.5), "e": (1.4, -0.5), "f": (2.8, 1.0),
       "g": (2.8, 0.0)}
W = {("a", "b"): 5, ("a", "c"): 7, ("a", "d"): 3, ("b", "d"): 6, ("b", "e"): 9, ("c", "d"): 8, ("c", "f"): 2,
     ("d", "e"): 4, ("d", "f"): 10, ("e", "g"): 1, ("f", "g"): 11}
EDGES = list(W)
LAB = {v: v for v in POS}
LPOS = {"a": "left", "b": "left", "c": "above", "d": "below right", "e": "below", "f": "right", "g": "right"}


def kruskal():
    """The edges by increasing weight, each with True when Kruskal's algorithm takes it."""
    comp = {v: v for v in POS}
    out = []
    for e in sorted(EDGES, key=W.get):
        cu, cv = comp[e[0]], comp[e[1]]
        out.append((e, cu != cv))
        if cu != cv:
            for x in comp:
                if comp[x] == cv:
                    comp[x] = cu
    return out


def weights(c, color="muted"):
    for (u, v), w in W.items():
        p, q = POS[u], POS[v]
        c.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), str(w), pos="center", color=color, size="footnotesize",
                halo=True)
