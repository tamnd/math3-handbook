"""C7, Chapter 8, fig:mati-opening. The colored graph with the greedy failure and with the repaired tree.

The program runs the greedy choice, applies the chain g, d, f, a, e, b, h, and finds all trees with five colors."""

from itertools import combinations

from mhb.figlib import FULL, figure

AT = {1: (0, 1.5), 2: (2, 1.5), 3: (4, 1.5), 4: (0, 0), 5: (2, 0), 6: (4, 0)}
EDGE = dict(a=(1, 2), b=(1, 4), c=(1, 5), d=(2, 3), e=(2, 5), f=(3, 5), g=(3, 6), h=(4, 5), i=(5, 6))
COLOR = dict(zip("abcdefghi", (1, 2, 3, 4, 2, 1, 4, 5, 4)))


def parts(edges):
    at = {v: v for v in AT}
    for e in edges:
        p, q = (at[v] for v in EDGE[e])
        at = {v: q if x == p else x for v, x in at.items()}
    return len(set(at.values()))


def good(edges):
    return parts(edges) == 6 - len(edges) and len({COLOR[e] for e in edges}) == len(edges)


GREEDY = ""
for e in EDGE:
    if good(GREEDY + e):
        GREEDY += e
assert GREEDY == "abcd" and not any(good(GREEDY + e) for e in "efghi")
TREE = "".join(sorted(set(GREEDY) ^ set("gdfaebh")))
assert TREE == "cefgh" and good(TREE)
assert ["".join(s) for s in combinations(EDGE, 5) if good("".join(s))] == ["cefgh", "cefhi"]
assert len({COLOR[e] for e in TREE}) == 5

ALT = ("Two copies of a graph with the vertices 1, 2, 3 in the upper row and 4, 5, 6 in the lower row. The edges with their colors are "
       "a from 1 to 2 color 1, b from 1 to 4 color 2, c from 1 to 5 color 3, d from 2 to 3 color 4, e from 2 to 5 color 2, f from 3 to 5 "
       "color 1, g from 3 to 6 color 4, h from 4 to 5 color 5, i from 5 to 6 color 4. In the left copy a, b, c, d are thick, and the "
       "vertex 6 has no thick edge. In the right copy c, e, f, g, h are thick and join all six vertices.")


def draw(c, thick):
    c.view(-0.45, 4.45, -0.45, 1.95)
    for e, (p, q) in EDGE.items():
        on = e in thick
        c.segment(AT[p], AT[q], color="accent" if on else "muted", width=2.2 if on else 0.8)
    for e, (p, q) in EDGE.items():
        (x0, y0), (x1, y1) = AT[p], AT[q]
        m = ((x0 + x1) / 2, (y0 + y1) / 2)
        c.rounded_rect(m[0] - 0.27, m[1] - 0.16, m[0] + 0.27, m[1] + 0.16, 0.08, color="accent" if e in thick else "muted", fill="white",
                       width=0.6)
        c.label(m, r"\text{" + e + r"}\,{:}\," + str(COLOR[e]), pos="center", size="scriptsize")
    for v, p in AT.items():
        c.circle(p, 0.2, color="ink", fill="white", width=0.8)
        c.label(p, str(v), pos="center", size="footnotesize")


@figure("c7-mati-opening", size=(FULL, 1.75), panels=2, alt=ALT)
def opening(left, right):
    draw(left, GREEDY)
    draw(right, TREE)
