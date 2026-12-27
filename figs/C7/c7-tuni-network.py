"""C7, Chapter 7, fig:tuni-network. A directed tree, an arc outside it, the path of the tree and the column of the arc.

The program finds the path from 3 to 6 in the tree and the signs of its arcs, and compares them with the column."""

from mhb.figlib import FULL, figure

TREE = {"a_1": (1, 2), "a_2": (3, 2), "a_3": (2, 4), "a_4": (4, 5), "a_5": (6, 4)}


def column(v, w):
    def walk(at, last):
        if at == w:
            return {}
        for e, (p, q) in TREE.items():
            if e != last and at in (p, q) and (r := walk(q if at == p else p, e)) is not None:
                return {e: 1 if at == p else -1} | r
        return None
    way = walk(v, None)
    return [way.get(e, 0) for e in TREE]


COL = column(3, 6)
assert COL == [0, 1, 1, 0, -1]
assert [column(*b) for b in ((1, 5), (5, 3), (6, 1))] == [[1, 0, 1, 1, 0], [0, -1, -1, -1, 0], [-1, 0, -1, 0, 1]]

AT = {1: (0, 2), 3: (0, 0), 2: (1.5, 1), 4: (3.6, 1), 5: (5.1, 2), 6: (5.1, 0)}
SIDE = {"a_1": "above right", "a_2": "below right", "a_3": "above", "a_4": "above left", "a_5": "below left"}
ALT = ("A tree with the vertices 1 to 6 and the arcs a1 from 1 to 2, a2 from 3 to 2, a3 from 2 to 4, a4 from 4 to 5 and a5 from 6 to 4. The "
       "arcs a2, a3 and a5 are thick. A dashed arc b goes below the tree from 3 to 6. On the right the column of b has the entries 0, 1, 1, 0, "
       "-1 for a1 to a5.")


@figure("c7-tuni-network", size=(FULL, 2.1), alt=ALT)
def network(c):
    c.view(-0.5, 8.6, -1.4, 2.5)
    r = 0.2
    for (e, (p, q)), s in zip(TREE.items(), COL):
        (x0, y0), (x1, y1) = AT[p], AT[q]
        d = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
        u = ((x1 - x0) / d, (y1 - y0) / d)
        c.arrow((x0 + r * u[0], y0 + r * u[1]), (x1 - r * u[0], y1 - r * u[1]), color="accent" if s else "ink", width=2.0 if s else 0.8)
        c.label(((x0 + x1) / 2, (y0 + y1) / 2), e, pos=SIDE[e], color="accent" if s else "ink")
    way = [(0.15 + 4.8 * t / 40, -0.2 - 0.85 * 4 * (t / 40) * (1 - t / 40)) for t in range(41)]
    c.path(way, color="ink", width=1.0, dash="dashed")
    c.arrow(way[-2], (5.02, -0.19), color="ink", width=1.0)
    c.label((2.55, -1.02), "b", pos="below")
    for v, p in AT.items():
        c.circle(p, r, color="ink", fill="white", width=0.8)
        c.label(p, str(v), pos="center", size="footnotesize")
    for i, (e, s) in enumerate(zip(TREE, COL)):
        y = 1.55 - 0.5 * i
        c.label((6.9, y), e, pos="center", color="muted")
        c.label((7.7, y), str(s), pos="center", color="accent" if s else "ink")
    c.label((7.7, 2.15), "b", pos="center", color="muted")
    for x, s in ((7.3, 1), (8.1, -1)):
        c.polyline([(x + 0.1 * s, 1.85), (x, 1.85), (x, -0.75), (x + 0.1 * s, -0.75)], color="ink", width=0.7)
