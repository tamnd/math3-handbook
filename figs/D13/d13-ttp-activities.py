"""D13, Chapter 11, fig:ttp-activities. The spanning tree B = {13, 14, 23} of K4 with the order
12 < 13 < 14 < 23 < 24 < 34. Checked below: the fundamental cycles are C(12) = {12, 13, 23}, C(24) = {13, 14, 23, 24}
and C(34) = {13, 14, 34}, so only 12 is externally active; the fundamental cuts are C*(13) = {12, 13, 24, 34},
C*(14) = {14, 24, 34} and C*(23) = {12, 23, 24}, so only 14 is internally active."""

from mhb.figlib import figure

V = [1, 2, 3, 4]
E = [(1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4)]
B = [(1, 3), (1, 4), (2, 3)]


def components(edges):
    comp = {v: {v} for v in V}
    for u, v in edges:
        if comp[u] is not comp[v]:
            merged = comp[u] | comp[v]
            for w in merged:
                comp[w] = merged
    return comp


def cycle(f):
    """The fundamental circuit of f: f and the tree edges e such that B - e + f is again a spanning tree."""
    return sorted([f] + [e for e in B if len(set(map(frozenset, components([g for g in B if g != e] + [f]).values())))
                         == 1])


def cut(e):
    comp = components([g for g in B if g != e])
    return sorted(g for g in E if comp[g[0]] is not comp[g[1]])


CYC = {f: cycle(f) for f in E if f not in B}
CUT = {e: cut(e) for e in B}
assert CYC == {(1, 2): [(1, 2), (1, 3), (2, 3)], (2, 4): [(1, 3), (1, 4), (2, 3), (2, 4)],
               (3, 4): [(1, 3), (1, 4), (3, 4)]}
assert CUT == {(1, 3): [(1, 2), (1, 3), (2, 4), (3, 4)], (1, 4): [(1, 4), (2, 4), (3, 4)],
               (2, 3): [(1, 2), (2, 3), (2, 4)]}
EX = [f for f, C in CYC.items() if min(C) == f]
IN = [e for e, C in CUT.items() if min(C) == e]
assert EX == [(1, 2)] and IN == [(1, 4)]

POS = {1: (0.0, 0.0), 2: (1.6, 0.0), 3: (0.8, 1.386), 4: (0.8, 0.462)}
OFF = {(1, 2): (0, -0.13), (1, 3): (-0.13, 0.07), (2, 3): (0.13, 0.07), (1, 4): (0.02, 0.12), (2, 4): (-0.02, 0.12),
       (3, 4): (0.12, 0.0)}


def name(e):
    return f"{e[0]}{e[1]}"


ALT = ("Two copies of K4 drawn as a triangle with the vertices 1 at the lower left, 2 at the lower right and 3 at the "
       "top, and the vertex 4 in the middle. In both, the tree edges 13, 14 and 23 are thick. Left: the edge 12 is "
       "dashed in the accent color; with the thick edges 13 and 23 it closes a triangle. The edges 24 and 34 are thin. "
       "Right: the edges 14, 24 and 34 at the vertex 4 are drawn in the accent color; they form the cut that "
       "separates the vertex 4 from the others when 14 is removed from the tree.")


@figure("d13-ttp-activities", size=(4.6, 2.0), aspect="equal", alt=ALT)
def activities(c):
    for ox, side in [(0.0, "left"), (2.6, "right")]:
        def at(v):
            return (ox + POS[v][0], POS[v][1])
        for e in E:
            p, q = at(e[0]), at(e[1])
            if side == "left" and e == (1, 2):
                c.segment(p, q, color="accent", width=1.4, dash="dashed")
            elif side == "right" and e in CUT[(1, 4)]:
                c.segment(p, q, color="accent", width=1.8 if e in B else 1.1)
            elif e in B:
                c.segment(p, q, color="ink", width=1.8)
            else:
                c.segment(p, q, color="muted", width=0.5)
            m = ((p[0] + q[0]) / 2 + OFF[e][0], (p[1] + q[1]) / 2 + OFF[e][1])
            c.label(m, name(e), pos="center", size="scriptsize")
        for v, pos in [(1, "below left"), (2, "below right"), (3, "above"), (4, "below")]:
            c.point(at(v), label=str(v), pos=pos, r=1.3, size="scriptsize")
