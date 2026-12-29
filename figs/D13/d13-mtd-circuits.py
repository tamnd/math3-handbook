"""D13, Chapter 8, fig:mtd-circuits. A theta graph: the vertices u (bottom) and v (top), the edge e = uv, a left
path u-p-q-v with three edges and a right path u-s-v with two edges. Checked: C1 = e + left path, C2 = e + right
path and C3 = left path + right path are cycles (connected, each vertex of degree 2); C3 = (C1 | C2) - e; the edge
f = p-q lies in C1 - C2 and in C3."""

from mhb.figlib import figure

POS = {"u": (0.0, 0.0), "v": (0.0, 2.0), "p": (-1.0, 0.6), "q": (-1.0, 1.4), "s": (1.0, 1.0)}
e = ("u", "v")
LEFT = [("u", "p"), ("p", "q"), ("q", "v")]
RIGHT = [("u", "s"), ("s", "v")]
f = ("p", "q")
C1, C2, C3 = set(LEFT) | {e}, set(RIGHT) | {e}, set(LEFT) | set(RIGHT)


def cycle(edges):
    deg = {}
    for a, b in edges:
        deg[a] = deg.get(a, 0) + 1
        deg[b] = deg.get(b, 0) + 1
    if any(d != 2 for d in deg.values()):
        return False
    seen, todo = set(), [next(iter(deg))]
    while todo:
        x = todo.pop()
        if x not in seen:
            seen.add(x)
            todo += [b if a == x else a for a, b in edges if x in (a, b)]
    return seen == set(deg)


assert cycle(C1) and cycle(C2) and cycle(C3)
assert C3 == (C1 | C2) - {e}
assert f in C1 - C2 and f in C3

ALL = [e] + LEFT + RIGHT
ALT = ("Three panels, each the same graph: a vertex u at the bottom and v at the top, joined by a straight vertical "
       "edge e, by a path of three edges that bends to the left, and by a path of two edges that bends to the right. "
       "The middle edge of the left path is labelled f. (a) C1: the edge e and the left path are thick. (b) C2: the "
       "edge e and the right path are thick. (c) C3: the left path and the right path are thick, and e is dashed.")


@figure("d13-mtd-circuits", size=(4.4, 1.9), panels=3, aspect="equal", alt=ALT)
def circuits(*cs):
    for c, (cyc, cap) in zip(cs, ((C1, r"$C_1$"), (C2, r"$C_2$"), (C3, r"$C_3$"))):
        for x in ALL:
            p, q = POS[x[0]], POS[x[1]]
            if x == e and x not in cyc:
                c.segment(p, q, color="muted", width=0.8, dash="dashed")
            elif x in cyc:
                c.segment(p, q, color="accent", width=1.8)
            else:
                c.segment(p, q, color="light", width=0.7)
        c.label((0.0, 1.0), "e", pos="left", gap=2.5)
        c.label((-1.0, 1.0), "f", pos="left", gap=2.5)
        c.point(POS["u"], label="u", pos="below", r=2.0)
        c.point(POS["v"], label="v", pos="above", r=2.0)
        for x in ("p", "q", "s"):
            c.point(POS[x], r=1.6)
        c.caption = cap
