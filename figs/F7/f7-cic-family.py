"""F7, Chapter 9, fig:cic-family. The calculus of constructions, the calculus of inductive constructions, and Coq
and Lean as its two versions.

NODES holds the systems with the works that defined them (the keys of refs/ cited in Section 9.1), and DIFF the four
differences of Section 9.1 between Coq and Lean, three of which the figure shows. The program checks that each child
has a parent above it.
"""

from mhb.figlib import FULL, figure

NODES = {
    "coc": ("calculus of constructions", "Coquand and Huet 1988", None),
    "cic": ("calculus of inductive constructions", "Coquand and Paulin 1990", "coc"),
    "coq": ("Coq", "cumulative universes, fix with a guard", "cic"),
    "lean": ("Lean", "no cumulativity, recursors, proof irrelevance", "cic"),
}
EDGE = {"cic": "inductive types, universes, global environment"}
DIFF = ["universes", "recursion", "proof irrelevance", "quotients"]
assert all(NODES[k][2] in NODES for k in NODES if NODES[k][2]) and len(DIFF) == 4

H = 2.05
POS = {"coc": (FULL / 2, H - 0.25), "cic": (FULL / 2, H - 1.0), "coq": (1.3, 0.3), "lean": (FULL - 1.45, 0.3)}
assert all(POS[k][1] < POS[NODES[k][2]][1] for k in NODES if NODES[k][2])
W = {"coc": 2.2, "cic": 2.6, "coq": 2.3, "lean": 2.7}
ALT = ("A family tree of four boxes. At the top, the calculus of constructions of Coquand and Huet, 1988, a corner of "
       "the lambda cube. An arrow labelled inductive types, universes and a global environment goes down to the "
       "calculus of inductive constructions of Coquand and Paulin, 1990. Two arrows go down from it: on the left "
       "to Coq, with cumulative universes and fixpoints with a guard; on the right to Lean, with no cumulativity, "
       "recursors and proof irrelevance.")


@figure("f7-cic-family", size=(FULL, H), alt=ALT)
def family(c):
    c.view(0, FULL, 0, H)
    hh = 0.22
    for k, (name, sub, parent) in NODES.items():
        x, y = POS[k]
        w = W[k] / 2
        col = "series2" if k == "lean" else ("series1" if k == "coq" else "ink")
        c.rounded_rect(x - w, y - hh, x + w, y + hh, 0.05, color=col, width=0.6)
        c.text((x, y + 0.08), name, size="footnotesize", color=col)
        c.text((x, y - 0.1), sub, size="scriptsize", color="muted")
        if parent:
            px, py = POS[parent]
            c.arrow((px, py - hh - 0.02), (x, y + hh + 0.02), width=0.6, color="ink")
    x, y = POS["cic"]
    c.text((x + 0.08, (y + POS["coc"][1]) / 2), EDGE["cic"], pos="right", size="scriptsize", color="series2")
