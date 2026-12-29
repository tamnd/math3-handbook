"""F10, Chapter 8, fig:lawt-graph-operators. The four operators on the truth values of graphs.

The truth values of graphs have two vertices and five edges 1, st, s, t, 0, the sieves on E. Each panel draws the five
edges as dots in a row, and an arrow from each edge to its image under one operator; an edge that does not move has no
arrow. The program finds the operators by the search of Section 8.3 (there are four), names them by their tables (the
identity, the constant map at the top, the square of the negation, and the one left), and checks the table of
@ex:lawt-graph-operators for each panel.
"""

import numpy as np

from mhb.figlib import FULL, figure

from _lawt import EDGES, compose, graph_neg, graph_operators

OPS = graph_operators()
assert len(OPS) == 4
IDENT = ({0: 0, 1: 1}, {e: e for e in EDGES})
CONST = ({0: 1, 1: 1}, {e: "1" for e in EDGES})
NEG = graph_neg()
NOTNOT = compose(NEG, NEG)
REST = [o for o in OPS if o not in (IDENT, CONST, NOTNOT)]
assert IDENT in OPS and CONST in OPS and NOTNOT in OPS and len(REST) == 1
VOR = REST[0]

TABLE = {                        # the rows of the table in Section 8.3: images of 1, st, s, t, 0, and whether 0 covers V
    "1_\\Omega": (IDENT, ("1", "st", "s", "t", "0"), False),
    "\\neg\\neg": (NOTNOT, ("1", "1", "s", "t", "0"), False),
    "v \\vee {-}": (VOR, ("1", "st", "st", "st", "st"), True),
    "\\top \\, !_\\Omega": (CONST, ("1", "1", "1", "1", "1"), True),
}
for name, (op, row, covers_v) in TABLE.items():
    assert tuple(op[1][e] for e in EDGES) == row
    assert (op[0][0] == 1) == covers_v

TEX = {"1": "1", "st": "st", "s": "s", "t": "t", "0": "0"}
X = {e: i for i, e in enumerate(EDGES)}

ALT = ("Four panels, each with five dots in a row named 1, st, s, t and 0. In the panel of the identity there is no "
       "arrow. In the panel of not not one arrow goes from st to 1. In the panel of v or minus, arrows go from s, t "
       "and 0 to st. In the panel of the constant map, arrows go from st, s, t and 0 to 1.")


def panel(c, name):
    op, row, _ = TABLE[name]
    c.view(-0.4, 4.4, -0.35, 1.15)
    for e in EDGES:
        c.point((X[e], 0.0), r=2.0)
        c.label((X[e], 0.0), TEX[e], pos="below", size="footnotesize", gap=3.0)
    for e, img in zip(EDGES, row):
        if img == e:
            continue
        a, b = X[e], X[img]
        h = 0.22 + 0.16 * abs(a - b)
        ts = np.linspace(0.0, 1.0, 30)
        pts = [((1 - t) ** 2 * a + 2 * t * (1 - t) * (a + b) / 2 + t ** 2 * b,
                2 * t * (1 - t) * h + 0.08) for t in ts]
        c.path(pts, color="accent", arrow="->", smooth=True)
    c.caption = f"${name}$"


@figure("f10-lawt-graph-operators", size=(FULL * 0.9, 2.5), panels=4, cols=2, alt=ALT)
def graph_ops(a, b, c, d):
    for cv, name in zip((a, b, c, d), TABLE):
        panel(cv, name)
