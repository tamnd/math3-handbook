"""F2, Chapter 11, fig:inc-road. The results of the chapter as a graph. Dashed boxes are stated without
proof: representability, which F5 proves, and the derivability conditions, of which F5 proves the first. The other
boxes are proved in the chapter.

The program checks that each edge joins two boxes, that boxes do not overlap, and that the graph has no cycle.
"""

from mhb.figlib import FULL, figure

BW, BH = 2.8, 0.62
NODES = {
    "coding": (1.6, 3.6, "Gödel numbering", False),
    "beta": (1.6, 1.4, "β function", False),
    "rep": (4.8, 2.5, "representability", True),
    "diag": (8.0, 2.5, "diagonal lemma", False),
    "dc": (8.0, 0.55, "derivability conditions", True),
    "tarski": (11.6, 4.1, "Tarski's theorem", False),
    "church": (11.6, 3.05, "undecidability", False),
    "first": (11.6, 2.0, "first theorem", False),
    "second": (11.6, 0.55, "second theorem", False),
}
EDGES = [("coding", "rep"), ("beta", "rep"), ("rep", "diag"), ("diag", "tarski"), ("diag", "church"),
         ("diag", "first"), ("first", "second"), ("dc", "second")]
assert all(a in NODES and b in NODES for a, b in EDGES)
_ks = list(NODES)
for i, a in enumerate(_ks):
    for b in _ks[i + 1:]:
        xa, ya, xb, yb = NODES[a][0], NODES[a][1], NODES[b][0], NODES[b][1]
        assert abs(xa - xb) >= BW + 0.2 or abs(ya - yb) >= BH + 0.2, (a, b)
_order = {k: i for i, k in enumerate(["coding", "beta", "rep", "diag", "dc", "first", "tarski", "church", "second"])}
assert all(_order[a] < _order[b] for a, b in EDGES)

ALT = ("A graph of nine boxes with arrows. Gödel numbering and the beta function lead to representability, drawn "
       "with a dashed edge as a stated result. Representability leads to the diagonal lemma, which leads to "
       "Tarski's theorem, to undecidability and to the first theorem. The first theorem and the derivability "
       "conditions, also dashed, lead to the second theorem.")

H_IN = 1.95


def side(p, q):
    """The point where the segment from the centre p toward q leaves the box around p."""
    (x0, y0), (x1, y1) = p, q
    dx, dy = x1 - x0, y1 - y0
    t = min((BW / 2) / abs(dx) if dx else 1e9, (BH / 2) / abs(dy) if dy else 1e9)
    return (x0 + t * dx, y0 + t * dy)


@figure("f2-inc-road", size=(FULL, H_IN), alt=ALT)
def road(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    for x, y, words, stated in NODES.values():
        c.rounded_rect(x - BW / 2, y - BH / 2, x + BW / 2, y + BH / 2, 0.15, color="muted" if stated else "accent",
                       width=0.6, dash="dashed" if stated else "solid")
        c.text((x, y), words, size="footnotesize")
    for a, b in EDGES:
        p, q = NODES[a][:2], NODES[b][:2]
        c.arrow(side(p, q), side(q, p), color="muted", width=0.5)
