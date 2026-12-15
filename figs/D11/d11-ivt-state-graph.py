"""D11, Chapter 2, fig:ivt-state-graph. The state graph of three coins when a move turns over two of them.

The eight states are the strings of H and T; a move turns over two coins, so each state has three neighbours. The
method: the program builds the graph from the move and finds its components by search. There are two, each a
complete graph on four states: the states with an even number of heads, and those with an odd number. The two
components are drawn in two shades.
"""

from itertools import combinations, product

from mhb.figlib import FULL, figure, tint

STATES = ["".join(s) for s in product("HT", repeat=3)]


def flip(s, i, j):
    t = list(s)
    for k in (i, j):
        t[k] = "T" if t[k] == "H" else "H"
    return "".join(t)


EDGES = {frozenset((s, flip(s, i, j))) for s in STATES for i, j in combinations(range(3), 2)}


def component(s):
    seen, todo = {s}, [s]
    while todo:
        u = todo.pop()
        for e in EDGES:
            if u in e:
                (v,) = e - {u}
                if v not in seen:
                    seen.add(v)
                    todo.append(v)
    return frozenset(seen)


COMPS = {component(s) for s in STATES}
EVEN = sorted(s for s in STATES if s.count("H") % 2 == 0)
ODD = sorted(s for s in STATES if s.count("H") % 2 == 1)
assert COMPS == {frozenset(EVEN), frozenset(ODD)} and len(EDGES) == 12
assert all(frozenset(e) in EDGES for comp in (EVEN, ODD) for e in combinations(comp, 2))

ALT = ("Two groups of four states each, drawn as squares with both diagonals. The left group, lightly shaded, holds "
       "TTT, HHT, HTH and THH, with an even number of heads. The right group, in a darker shade, holds HHH, HTT, "
       "THT and TTH, with an odd number of heads. Every two states in a group are joined, and no line joins the "
       "groups.")

SQ = [(0, 1), (1, 1), (1, 0), (0, 0)]


@figure("d11-ivt-state-graph", size=(FULL, 1.7), alt=ALT)
def state_graph(c):
    for x0, comp, k in ((0.0, ["TTT", "HHT", "THH", "HTH"], 0.85), (3.0, ["HHH", "HTT", "TTH", "THT"], 0.6)):
        pts = {s: (x0 + 1.4 * a, 1.2 * b) for s, (a, b) in zip(comp, SQ)}
        for u, v in combinations(comp, 2):
            assert frozenset((u, v)) in EDGES
            c.segment(pts[u], pts[v], color="ink", width=0.6)
        for s, p in pts.items():
            c.rounded_rect(p[0] - 0.3, p[1] - 0.14, p[0] + 0.3, p[1] + 0.14, 0.06, color="ink", width=0.5,
                           fill=tint("accent", k))
            c.text(p, s, size="footnotesize")
    c.text((0.7, -0.45), "even number of heads", size="footnotesize")
    c.text((3.7, -0.45), "odd number of heads", size="footnotesize")
