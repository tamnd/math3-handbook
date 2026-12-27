"""C7, Chapter 5, fig:wmat-expand. An inner blossom with five nodes before and after it is expanded.

The program finds the way with an even number of edges from p to q, matches the other nodes in pairs, and checks that the
matching and the labels are correct afterwards."""

from math import cos, pi, sin

from mhb.figlib import FULL, figure, tint

CYCLE = ["p", "x", "q", "y", "z"]
i, j = CYCLE.index("p"), CYCLE.index("q")
one = CYCLE[i:j + 1]
two = [CYCLE[(j + k) % 5] for k in range((i - j) % 5 + 1)]
STAY, REST = (one, two[1:-1]) if len(one) % 2 else (two, one[1:-1])
assert STAY == ["p", "x", "q"] and REST == ["y", "z"]
LABEL = {v: "inner" if k % 2 == 0 else "outer" for k, v in enumerate(STAY)} | {v: "away" for v in REST}
assert LABEL["p"] == LABEL["q"] == "inner"
MATCH = {frozenset(STAY[k:k + 2]) for k in range(0, len(STAY) - 1, 2)} | {frozenset(REST)} | {frozenset("qw")}
assert sorted(v for e in MATCH for v in e) == sorted(CYCLE + ["w"])

ALT = ("Two panels. Left: a large white circle contains a cycle of five small nodes, among them p at the left and q at the right. A "
       "thin edge joins a filled node outside to p, and a thick edge joins q to another filled node outside. Right: the large "
       "circle is gone. The way from the left filled node goes over p, a filled node at the top and q to the right filled node. "
       "Its edges are thin, thick, thin and thick by turns, and p and q are white. The two nodes at the bottom are gray with a "
       "dashed border, a thick edge joins them, and dotted edges join them to p and to q.")
ANG = {"x": 90, "q": 18, "y": -54, "z": -126, "p": 162}
AT = {v: (cos(a * pi / 180), sin(a * pi / 180)) for v, a in ANG.items()} | {"u": (-2.6, 0.31), "w": (2.6, 0.31)}
FILL = {"outer": tint("accent", 0.65), "inner": "white", "away": tint("muted", 0.7)}


def node(c, v, kind):
    c.circle(AT[v], 0.24, fill=FILL[kind], width=0.7, dash="dashed" if kind == "away" else "solid")
    if v in "pq":
        c.label(AT[v], v, pos="center", size="footnotesize")


@figure("c7-wmat-expand", size=(FULL, 1.75), panels=2, alt=ALT)
def expand(a, b):
    a.circle((0, 0), 1.55, fill="white", width=0.8)
    a.segment(AT["u"], AT["p"], width=0.8)
    a.segment(AT["q"], AT["w"], color="accent", width=2.0)
    for k in range(5):
        a.segment(AT[CYCLE[k]], AT[CYCLE[(k + 1) % 5]], width=0.6)
    for v in CYCLE:
        node(a, v, "inner")
    b.segment(AT["u"], AT["p"], width=0.8)
    b.segment(AT["q"], AT["w"], color="accent", width=2.0)
    for k in range(5):
        e = (CYCLE[k], CYCLE[(k + 1) % 5])
        if frozenset(e) in MATCH:
            b.segment(AT[e[0]], AT[e[1]], color="accent", width=2.0)
        elif set(e) <= set(STAY):
            b.segment(AT[e[0]], AT[e[1]], width=0.8)
        else:
            b.segment(AT[e[0]], AT[e[1]], width=0.8, color="muted", dash="dotted")
    for v in CYCLE:
        node(b, v, LABEL[v])
    for c in (a, b):
        c.view(-2.95, 2.95, -1.7, 1.7)
        node(c, "u", "outer")
        node(c, "w", "outer")
    a.caption = "before"
    b.caption = "after"
