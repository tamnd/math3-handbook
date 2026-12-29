"""D15, Chapter 1, fig:mcut-k4. One run of the contraction algorithm on K_4, step by step.

The program contracts the edge ab, then one of the two edges between ab and c, and checks the numbers of edges, 6, 5
and 3, and that the last cut, the three edges at d, is a minimum cut. It also computes the exact law of the cut over
all runs, by a table over the partitions, and checks that a minimum cut comes out with probability 4/5.
"""

from fractions import Fraction
from itertools import combinations

from mhb.figlib import FULL, figure, style

V = "abcd"
K4 = [frozenset(e) for e in combinations(V, 2)]


def contract(groups, edges, e):
    """Merge the two groups at the ends of e; keep the parallel edges and drop the loops."""
    a, b = (g for g in groups if g & e)
    merged = a | b
    groups = [g for g in groups if g not in (a, b)] + [merged]
    return groups, [f for f in edges if not f <= merged]


def law(edges):
    """The exact law of the final cut, as the group of the vertex a."""
    level = {frozenset(frozenset(v) for v in V): Fraction(1)}
    for _ in range(len(V) - 2):
        nxt = {}
        for part, p in level.items():
            live = [f for f in edges if not any(f <= g for g in part)]
            for f in live:
                gs, _ = contract(list(part), edges, f)
                key = frozenset(gs)
                nxt[key] = nxt.get(key, 0) + p / len(live)
        level = nxt
    return level


def cut_size(part, edges):
    a = next(g for g in part if "a" in g)
    return sum(1 for f in edges if len(f & a) == 1)


g1, e1 = contract([frozenset(v) for v in V], K4, frozenset("ab"))
g2, e2 = contract(g1, e1, frozenset("ac"))
assert (len(K4), len(e1), len(e2)) == (6, 5, 3)
assert sorted(map(sorted, g2)) == [["a", "b", "c"], ["d"]] and all("d" in f for f in e2)
L = law(K4)
assert len(L) == 7 and min(cut_size(p, K4) for p in L) == 3
assert sum(p for part, p in L.items() if cut_size(part, K4) == 3) == Fraction(4, 5)

ALT = ("Three drawings from left to right with arrows between them. The first is K 4 with the vertices a and b at the "
       "top and d and c at the bottom; the edge from a to b is thick and colored. In the second, a and b are one "
       "vertex ab at the top. Two edges join ab to c, two join ab to d, and one joins c to d, five edges in all. One "
       "edge from ab to c is thick and colored. In the third, abc is one vertex at the top and d is at the bottom, "
       "with three parallel edges between them, colored as the cut. The three drawings say 6 edges, 5 edges and "
       "3 edges.")

PICK, CUT = "series1", "series2"


def parallel(c, p, q, k, colors, bend=0.16):
    """k edges between p and q, as arcs that bulge apart; colors[j] is the color of the j-th."""
    (x0, y0), (x1, y1) = p, q
    dx, dy = x1 - x0, y1 - y0
    d = (dx * dx + dy * dy) ** 0.5
    nx, ny = -dy / d, dx / d
    for j in range(k):
        o = (j - (k - 1) / 2) * bend * 2
        mx, my = (x0 + x1) / 2 + o * nx, (y0 + y1) / 2 + o * ny
        pts = [((1 - t) ** 2 * x0 + 2 * t * (1 - t) * mx + t * t * x1,
                (1 - t) ** 2 * y0 + 2 * t * (1 - t) * my + t * t * y1) for t in (i / 24 for i in range(25))]
        col = colors[j]
        c.path(pts, color=col, width=style.CURVE if col != "ink" else style.VECTOR)


def vertex(c, p, name, pos):
    c.point(p, r=2.4)
    c.label(p, name, pos=pos, size="footnotesize")


@figure("d15-mcut-k4", size=(FULL, 1.75), aspect="equal", alt=ALT)
def draw(c):
    # Panel 1: K_4.
    a, b, cc, d = (0.0, 1.0), (1.0, 1.0), (1.0, 0.0), (0.0, 0.0)
    for p, q in ((a, cc), (a, d), (b, cc), (b, d), (cc, d)):
        c.segment(p, q, width=style.VECTOR)
    c.segment(a, b, color=PICK, width=style.CURVE)
    for p, n, pos in ((a, "a", "above left"), (b, "b", "above right"), (cc, "c", "below right"),
                      (d, "d", "below left")):
        vertex(c, p, n, pos)
    c.text((0.5, -0.45), "6 edges", size="footnotesize")
    c.arrow((1.35, 0.5), (1.95, 0.5), width=style.VECTOR)
    # Panel 2: ab merged.
    ox = 2.3
    ab, c2, d2 = (ox + 0.5, 1.0), (ox + 1.0, 0.0), (ox + 0.0, 0.0)
    parallel(c, ab, c2, 2, ["ink", PICK])
    parallel(c, ab, d2, 2, ["ink", "ink"])
    c.segment(c2, d2, width=style.VECTOR)
    vertex(c, ab, "ab", "above")
    vertex(c, c2, "c", "below right")
    vertex(c, d2, "d", "below left")
    c.text((ox + 0.5, -0.45), "5 edges", size="footnotesize")
    c.arrow((ox + 1.35, 0.5), (ox + 1.95, 0.5), width=style.VECTOR)
    # Panel 3: abc merged; the cut is the three edges at d.
    ox = 4.6
    abc, d3 = (ox + 0.5, 1.0), (ox + 0.5, 0.0)
    parallel(c, abc, d3, 3, [CUT, CUT, CUT], bend=0.2)
    vertex(c, abc, "abc", "above")
    vertex(c, d3, "d", "below")
    c.text((ox + 0.5, -0.45), "3 edges", size="footnotesize")
