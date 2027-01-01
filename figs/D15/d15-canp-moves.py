"""D15, Chapter 11, fig:canp-moves. The three moves of the Jerrum-Sinclair chain (def:canp-js-chain).

Each panel shows the path 0 - 1 - 2 - 3 before a move (top) and after it (bottom). The program applies the rule of
def:canp-js-chain to the matching and the chosen edge e = 12 of each panel: e in M gives a down move; both ends free
gives an up move; one end free and the other covered by e' gives a slide M + e - e'. It checks that the rule gives
the move of the title and the matching drawn below, and that the result is a matching.
"""

from mhb.figlib import FULL, figure, style

EDGES = [(0, 1), (1, 2), (2, 3)]
E = (1, 2)


def covered(m):
    return [v for e in m for v in e]


def move(m, e):
    u, v = e
    if e in m:
        return "down", m - {e}, None
    cov = covered(m)
    if u not in cov and v not in cov:
        return "up", m | {e}, None
    if (u in cov) != (v in cov):
        w = u if u in cov else v
        e2 = next(f for f in m if w in f)
        return "slide", (m | {e}) - {e2}, e2
    return "none", m, None


PANELS = [("down", frozenset({(1, 2)})), ("up", frozenset()), ("slide", frozenset({(2, 3)}))]
RESULT = {}
for name, m in PANELS:
    kind, after, e2 = move(m, E)
    assert kind == name
    assert len(covered(after)) == len(set(covered(after)))
    RESULT[name] = (after, e2)
assert RESULT["down"][0] == frozenset() and RESULT["up"][0] == frozenset({E})
assert RESULT["slide"] == (frozenset({E}), (2, 3))

TITLE = {"down": r"\text{down move}", "up": r"\text{up move}", "slide": r"\text{slide}"}

ALT = ("Three panels side by side, titled down move, up move and slide. Each panel shows a path of four vertices "
       "at the top, an arrow pointing down, and the same path after the move at the bottom. Edges of the matching "
       "are thick and coloured, the other edges are thin and black, and the chosen middle edge e is dashed in the "
       "top row. Down move: the middle edge e is thick and dashed at the top, and no edge is thick at the bottom. "
       "Up move: no edge is thick "
       "at the top, and the middle edge is thick at the bottom. Slide: the right edge, labelled e', is thick at the "
       "top; at the bottom the middle edge is thick and the right edge is thin.")


def row(c, ox, oy, m, chosen, e2):
    pts = [(ox + 0.8 * i, oy) for i in range(4)]
    for u, v in EDGES:
        inm = (u, v) in m
        dash = "dashed" if chosen and (u, v) == E else "solid"
        c.segment(pts[u], pts[v], width=style.CURVE * 1.6 if inm else style.CTRL, dash=dash,
                  color="accent" if inm else "ink")
        if chosen and (u, v) == E:
            c.label(((pts[u][0] + pts[v][0]) / 2, oy), "e", pos="above", size="footnotesize", gap=5.0)
        if e2 is not None and (u, v) == e2:
            c.label(((pts[u][0] + pts[v][0]) / 2, oy), "e'", pos="above", size="footnotesize", gap=5.0)
    for p in pts:
        c.point(p, r=2.0)


@figure("d15-canp-moves", size=(0.95 * FULL, 2.2), alt=ALT)
def draw(c):
    for k, (name, m) in enumerate(PANELS):
        ox = 3.6 * k
        after, e2 = RESULT[name]
        c.label((ox + 1.2, 2.0), TITLE[name], pos="center", size="footnotesize")
        row(c, ox, 1.2, m, True, e2)
        c.arrow((ox + 1.2, 0.95), (ox + 1.2, 0.45), color="muted", width=style.CTRL)
        row(c, ox, 0.0, after, False, None)
