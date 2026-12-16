"""D2, Chapter 8, fig:lbl-components. A graph on [12] with four connected components.

The method: the program finds the components of the drawn graph by a search from each vertex, and checks that they
are the label sets {1, 5, 9, 12}, {2, 6, 7}, {3, 8, 10, 11} and {4}, which split [12]. Each component gets one of the
first four series colours.
"""

from mhb.figlib import FULL, figure, style

EDGES = [(1, 5), (5, 9), (9, 1), (9, 12), (2, 6), (6, 7), (3, 8), (8, 10), (10, 11), (11, 3)]
PARTS = [{1, 5, 9, 12}, {2, 6, 7}, {3, 8, 10, 11}, {4}]


def components():
    adj = {v: set() for v in range(1, 13)}
    for a, b in EDGES:
        adj[a].add(b)
        adj[b].add(a)
    seen, out = set(), []
    for v in range(1, 13):
        if v in seen:
            continue
        comp, todo = {v}, [v]
        while todo:
            for w in adj[todo.pop()]:
                if w not in comp:
                    comp.add(w)
                    todo.append(w)
        seen |= comp
        out.append(comp)
    return out


assert components() == PARTS
assert sorted(v for p in PARTS for v in p) == list(range(1, 13))

POS = {1: (0, 0.9), 5: (1.1, 0.9), 9: (0.55, 0), 12: (0.55, -0.95),
       2: (2.4, 0.6), 6: (3.2, -0.2), 7: (2.4, -0.9),
       3: (4.6, 0.8), 8: (5.7, 0.8), 10: (5.7, -0.3), 11: (4.6, -0.3),
       4: (7.0, 0.25)}
COL = {}
for k, p in enumerate(PARTS):
    for v in p:
        COL[v] = f"series{k + 1}"

ALT = ("Twelve numbered nodes in four groups, each group in its own colour. The first group is a triangle on 1, 5, 9 "
       "with 12 hanging from 9. The second is a path from 2 through 6 to 7. The third is a four-cycle 3, 8, 10, 11. "
       "The last is the single node 4.")

R = 0.22


@figure("d2-lbl-components", size=(FULL * 0.9, 1.4), alt=ALT)
def comps(c):
    for a, b in EDGES:
        c.segment(POS[a], POS[b], color=COL[a], width=style.CURVE)
    for v, p in POS.items():
        c.circle(p, R, color=COL[v], width=style.VECTOR, fill=f"{COL[v]}!15")
        c.label(p, str(v), pos="center", size="footnotesize")
