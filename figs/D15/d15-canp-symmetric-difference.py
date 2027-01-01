"""D15, Chapter 11, fig:canp-symmetric-difference. Two matchings I and F on 12 vertices and the components of I + F.

The program checks that I and F are matchings of the graph drawn, finds the components of the symmetric difference
I (+) F, and checks that, in the order of their smallest vertices, they are the path 0, 1, 2 that starts with an
edge of I at its smallest vertex, the cycle 3, 4, 5, 6 of length 4, and the path 7, 8, 9 that starts with an edge
of F at its smallest vertex. The edge {10, 11} lies in both matchings and so in no component.
"""

from mhb.figlib import FULL, figure, style

I = {(0, 1), (3, 4), (5, 6), (8, 9), (10, 11)}
F = {(1, 2), (4, 5), (3, 6), (7, 8), (10, 11)}


def is_matching(m):
    vs = [v for e in m for v in e]
    return len(vs) == len(set(vs))


assert is_matching(I) and is_matching(F)
SD = I ^ F
assert (10, 11) not in SD and len(SD) == 8


def components(es):
    adj = {}
    for u, v in es:
        adj.setdefault(u, []).append(v)
        adj.setdefault(v, []).append(u)
    seen, out = set(), []
    for s in sorted(adj):
        if s in seen:
            continue
        comp, stack = [], [s]
        while stack:
            x = stack.pop()
            if x not in seen:
                seen.add(x)
                comp.append(x)
                stack.extend(adj[x])
        out.append(sorted(comp))
    return out, adj


COMPS, ADJ = components(SD)
assert COMPS == [[0, 1, 2], [3, 4, 5, 6], [7, 8, 9]]
assert all(len(ADJ[v]) == 2 for v in COMPS[1])
assert (0, 1) in I and [v for v in COMPS[0] if len(ADJ[v]) == 1] == [0, 2]
assert (7, 8) in F and [v for v in COMPS[2] if len(ADJ[v]) == 1] == [7, 9]

POS = {0: (0.0, 0.0), 1: (0.0, 0.9), 2: (0.0, 1.8),
       3: (1.3, 0.35), 4: (2.2, 0.35), 5: (2.2, 1.45), 6: (1.3, 1.45),
       7: (3.5, 0.0), 8: (3.5, 0.9), 9: (3.5, 1.8),
       10: (4.8, 0.35), 11: (4.8, 1.45)}
ANG = {0: 180, 1: 180, 2: 180, 3: 225, 4: 315, 5: 45, 6: 135, 7: 0, 8: 0, 9: 0, 10: 0, 11: 0}

ALT = ("Twelve vertices numbered 0 to 11, in four groups from left to right. First a vertical path 0, 1, 2 from "
       "bottom to top: the edge 01 is solid and the edge 12 is dashed. Then a square 3, 4, 5, 6 whose sides 34 and "
       "56 are solid and whose sides 45 and 36 are dashed. Then a vertical path 7, 8, 9: the edge 78 is dashed and "
       "the edge 89 is solid. Last the vertical edge from 10 to 11, drawn as a solid and a dashed line side by side. "
       "The solid edges in one colour form the matching I, the dashed edges in another colour form F. Small grey "
       "words above the four groups read path, cycle, path and I cap F.")


@figure("d15-canp-symmetric-difference", size=(0.95 * FULL, 2.0), alt=ALT)
def draw(c):
    for u, v in sorted(I - F):
        c.segment(POS[u], POS[v], color="series1", width=style.CURVE)
    for u, v in sorted(F - I):
        c.segment(POS[u], POS[v], color="series2", width=style.CURVE, dash="dashed")
    (x0, y0), (x1, y1) = POS[10], POS[11]
    c.segment((x0 - 0.06, y0), (x1 - 0.06, y1), color="series1", width=style.CURVE)
    c.segment((x0 + 0.06, y0), (x1 + 0.06, y1), color="series2", width=style.CURVE, dash="dashed")
    for v, p in POS.items():
        c.point(p, r=2.0)
        c.label(p, str(v), pos=ANG[v], size="footnotesize", gap=4.5)
    c.label((0.0, 2.35), r"\text{path}", pos="center", size="scriptsize", color="muted")
    c.label((1.75, 2.0), r"\text{cycle}", pos="center", size="scriptsize", color="muted")
    c.label((3.5, 2.35), r"\text{path}", pos="center", size="scriptsize", color="muted")
    c.label((4.8, 2.0), r"I \cap F", pos="center", size="scriptsize", color="muted")
