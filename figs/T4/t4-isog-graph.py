"""T4, Chapter 9, fig:isog-graph.

The component of y^2 = x^3 + 2x + 3 in the graph of 2-isogenies over F_101. Vertices are j-invariants; an edge
joins j and j' when a 2-isogeny over F_101 goes from a curve with invariant j to one with invariant j'. The 12
vertices form a volcano: a triangle 28, 30, 65 at the top (the crater), one vertex below each (27, 98, 60), and two
leaves below each of those (45, 68; 22, 74; 39, 62). All twelve curves have trace 6 up to sign.

The method: the program starts from y^2 = x^3 + 2x + 3, takes every root e of x^3 + ax + b in F_101, applies Velu's
formulas a' = a - 5v, b' = b - 7ev with v = 3e^2 + a, and repeats on the new curves until no new j-invariant
appears. It checks the vertex set and the edges drawn.
"""

from mhb.figlib import figure

PR = 101


def jinv(a, b):
    return 1728 * 4 * a ** 3 * pow(4 * a ** 3 + 27 * b * b, -1, PR) % PR


def explore(a, b):
    curves, edges, queue = {jinv(a, b): (a, b)}, {}, [jinv(a, b)]
    while queue:
        j = queue.pop(0)
        a, b = curves[j]
        for e in range(PR):
            if (e ** 3 + a * e + b) % PR == 0:
                v = 3 * e * e + a
                a2, b2 = (a - 5 * v) % PR, (b - 7 * e * v) % PR
                k = jinv(a2, b2)
                edges.setdefault(j, set()).add(k)
                if k not in curves:
                    curves[k] = (a2, b2)
                    queue.append(k)
    return curves, edges


CURVES, EDGES = explore(2, 3)
assert sorted(CURVES) == [22, 27, 28, 30, 39, 45, 60, 62, 65, 68, 74, 98]
TOP = [28, 30, 65]
MID = {28: 27, 30: 98, 65: 60}
LEAF = {27: (45, 68), 98: (22, 74), 60: (39, 62)}
DRAWN = set()
for i, j in enumerate(TOP):
    DRAWN.add(frozenset((j, TOP[(i + 1) % 3])))
    DRAWN.add(frozenset((j, MID[j])))
for m, ls in LEAF.items():
    for leaf in ls:
        DRAWN.add(frozenset((m, leaf)))
ALL = {frozenset((j, k)) for j, ks in EDGES.items() for k in ks}
assert ALL == DRAWN, (ALL ^ DRAWN)

ALT = ("A graph of 12 numbered dots. At the top three dots 28, 30 and 65 form a triangle. Below each hangs one "
       "dot: 27 under 28, 98 under 30, 60 under 65. Below each of these hang two leaves: 45 and 68, 22 and 74, "
       "39 and 62.")


@figure("t4-isog-graph", size=(4.4, 2.3), aspect="auto", alt=ALT)
def graph(c):
    c.view(-0.4, 6.4, -0.5, 3.3)
    pos = {28: (1.0, 2.6), 30: (3.0, 2.95), 65: (5.0, 2.6)}
    for i, j in enumerate(TOP):
        pos[MID[j]] = (1.0 + 2.0 * i, 1.4)
    for i, (m, ls) in enumerate(LEAF.items()):
        x = pos[m][0]
        pos[ls[0]], pos[ls[1]] = (x - 0.55, 0.15), (x + 0.55, 0.15)
    for e in DRAWN:
        j, k = tuple(e)
        crater = j in TOP and k in TOP
        c.segment(pos[j], pos[k], color="series1" if crater else "muted", width=0.9 if crater else 0.5)
    for j, p in pos.items():
        c.point(p, color="series1" if j in TOP else "ink", r=2.0)
        c.label(p, str(j), pos="above" if j in TOP else ("left" if j in MID.values() else "below"),
                size="scriptsize")
