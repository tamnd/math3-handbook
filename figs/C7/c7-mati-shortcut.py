"""C7, Chapter 8, fig:mati-shortcut. A path with a shortcut in the exchange graph, and why it fails.

The program checks the arcs, applies the long path and the short path, and tests both results for cycles and colors."""

from mhb.figlib import FULL, figure

EDGE = dict(x0=(3, 4), y1=(1, 2), x1=(1, 3), y2=(2, 3), x2=(1, 3))
COLOR = dict(x0=1, y1=1, x1=2, y2=2, x2=3)
IN = ["y1", "y2"]


def forest(s):
    at = {v: v for v in range(1, 5)}
    for e in s:
        p, q = (at[v] for v in EDGE[e])
        if p == q:
            return False
        at = {v: q if x == p else x for v, x in at.items()}
    return True


def colors(s):
    return len({COLOR[e] for e in s}) == len(s)


def swap(y, x):
    return [e for e in IN if e != y] + [x]


OUT = ["x0", "x1", "x2"]
FIRST = [(y, x) for y in IN for x in OUT if forest(swap(y, x))]
SECOND = [(x, y) for y in IN for x in OUT if colors(swap(y, x))]
assert [x for x in OUT if forest(IN + [x])] == ["x0"] and [x for x in OUT if colors(IN + [x])] == ["x2"]
LONG, SHORT = ["x0", "y1", "x1", "y2", "x2"], ["x0", "y1", "x2"]
for way in (LONG, SHORT):
    assert all(s in FIRST + SECOND for s in zip(way, way[1:]))
bad, good = set(IN) ^ set(LONG), set(IN) ^ set(SHORT)
assert not forest(bad) and colors(bad) and forest(good) and colors(good)
SHOWN = [s for s in FIRST + SECOND if s[1] != "x0" and s[0] != "x2" and s != ("y2", "x1")]
assert sorted(SHOWN) == sorted([("x0", "y1"), ("y1", "x1"), ("x1", "y2"), ("y2", "x2"), ("y1", "x2")])

V = {1: (0, 0), 2: (1.1, 1.5), 3: (2.2, 0), 4: (3.6, 0)}
W = {"x0": (0, 1.5), "y1": (1.15, 1.5), "x1": (1.15, 0.0), "y2": (2.6, 0.0), "x2": (2.6, 1.5)}
NAME = {k: f"{k[0]}_{k[1]}" for k in EDGE}

ALT = ("Two panels. (a) A graph with the vertices 1, 2, 3, 4: the thick edges y1 from 1 to 2 with color 1 and y2 from 2 to 3 with color 2, "
       "two parallel edges x1 with color 2 and x2 with color 3 from 1 to 3, and x0 from 3 to 4 with color 1. (b) The exchange graph with the "
       "thin arcs from y1 to x1, x1 to y2 and y2 to x2, and the thick arcs from x0 to y1 and from y1 to x2.")


@figure("c7-mati-shortcut", size=(FULL, 1.75), panels=2, alt=ALT)
def shortcut(a, b):
    a.view(-0.4, 4.0, -0.75, 1.85)
    a.segment(V[1], V[2], color="accent", width=2.2)
    a.segment(V[2], V[3], color="accent", width=2.2)
    a.segment(V[3], V[4], color="ink", width=0.9)
    for s in (0.28, -0.28):
        a.path([(2.2 * t / 20, s * 4 * (t / 20) * (1 - t / 20)) for t in range(21)], color="ink", width=0.9)
    for e, p, pos in (("y1", (0.5, 0.8), "above left"), ("y2", (1.7, 0.8), "above right"), ("x1", (1.1, 0.27), "above"),
                      ("x2", (1.1, -0.29), "below"), ("x0", (2.9, 0.02), "above")):
        a.label(p, f"{NAME[e]} : {COLOR[e]}", pos=pos, size="footnotesize", color="accent" if e in IN else "ink")
    for v, p in V.items():
        a.circle(p, 0.17, color="ink", fill="white", width=0.8)
        a.label(p, str(v), pos="center", size="scriptsize")
    b.view(-0.4, 3.0, -0.45, 1.95)
    for p, q in SHOWN:
        (x0, y0), (x1, y1) = W[p], W[q]
        n = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
        ux, uy = (x1 - x0) / n * 0.25, (y1 - y0) / n * 0.25
        on = (p, q) in zip(SHORT, SHORT[1:])
        b.arrow((x0 + ux, y0 + uy), (x1 - ux, y1 - uy), color="accent" if on else "ink", width=1.8 if on else 0.9)
    for v, p in W.items():
        b.circle(p, 0.23, color="accent" if v in IN else "ink", fill="white", width=1.8 if v in IN else 0.9)
        b.label(p, NAME[v], pos="center", size="footnotesize")
