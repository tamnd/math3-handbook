"""C7, Chapter 5, fig:wmat-dual-change. Two alternating trees with the signs of the change of the dual solution.

The program checks that each inner node has one child, that this child is its partner in the matching, and that the nodes
of the trees are outer and inner by turns."""

from mhb.figlib import FULL, figure, tint

AT = {"r": (0, 0), "s": (1.3, 0.8), "t": (2.6, 0.8), "B": (1.5, -0.85), "w": (3.0, -0.85), "q": (7.6, 0), "p": (6.3, 0),
      "o": (5.0, 0), "x": (4.2, 1.5), "y": (5.5, 1.5)}
TREE = [("r", "s"), ("s", "t"), ("r", "B"), ("B", "w"), ("q", "p"), ("p", "o")]
MATCH = {("s", "t"), ("B", "w"), ("p", "o"), ("x", "y")}
SIGN = {"r": 1, "q": 1}
for u, v in TREE:
    SIGN[v] = -SIGN[u]
    assert ((u, v) in MATCH) == (SIGN[u] == -1)
for v, s in SIGN.items():
    if s < 0:
        assert sum(u == v for u, _ in TREE) == 1
ONE, TWO = ("t", "x"), ("w", "o")
assert SIGN["t"] == SIGN["w"] == SIGN["o"] == 1 and "x" not in SIGN

ALT = ("Two trees and one matched pair of nodes outside of them. The left tree has a filled root with a plus sign. It has two white "
       "inner nodes with minus signs, one of them large with five small points in it. A thick edge joins each inner node to a filled "
       "node with a plus sign. The right tree has a filled root, one white inner node and one filled node, with the same signs. The "
       "dashed edge 1 joins a filled node of the left tree to a node of the pair outside. The dashed edge 2 joins filled nodes of "
       "the two trees.")


@figure("c7-wmat-dual-change", size=(FULL, 1.95), alt=ALT)
def change(c):
    for e in TREE + [("x", "y")]:
        thick = e in MATCH
        c.segment(AT[e[0]], AT[e[1]], color="accent" if thick else "ink", width=2.0 if thick else 0.8)
    for e, name, pos in ((ONE, "1", "above left"), (TWO, "2", "below right")):
        p, q = AT[e[0]], AT[e[1]]
        c.segment(p, q, width=0.9, dash="dashed")
        c.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), name, pos=pos, size="footnotesize")
    for v, p in AT.items():
        big = v == "B"
        s = SIGN.get(v, 0)
        c.circle(p, 0.44 if big else 0.22, fill=tint("accent", 0.65) if s > 0 else tint("muted", 0.8) if s == 0 else "white",
                 width=0.7)
        if big:
            ring = [(-0.27, 0.05), (-0.09, 0.28), (0.2, 0.2), (0.2, -0.2), (-0.15, -0.26)]
            pts = [(p[0] + x, p[1] + y) for x, y in ring]
            c.polygon(pts, color="muted", width=0.4)
            for t in pts:
                c.point(t, r=1.1)
        if s:
            at = (p[0], p[1] - 0.68) if big else p
            c.label(at, "+" if s > 0 else "-", pos="center", size="footnotesize")
    c.label((4.85, 1.95), r"\mathrm{away}", pos="center", size="footnotesize", color="muted")
