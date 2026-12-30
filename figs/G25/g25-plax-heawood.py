"""G25, Chapter 1, fig:plax-heawood. The incidence graph of the plane of order 2.

The point i stands at the place 2i of 14 places on a circle, and the line L_i = {i, i+1, i+3} at the place 2i+1. The
program checks that the seven edges that are not on the circle join L_i to i+3, that the shortest cycle has length 6,
and that the thick edges form such a cycle.
"""

import math

from mhb.figlib import FULL, figure

EDGES = {(f"P{(i + s) % 7}", f"L{i}") for i in range(7) for s in (0, 1, 3)}
assert len(EDGES) == 21
ADJ = {}
for p, q in EDGES:
    ADJ.setdefault(p, set()).add(q)
    ADJ.setdefault(q, set()).add(p)


def cycles(n):
    """All cycles of length n, as sets of edges."""
    out = set()

    def go(path):
        for y in ADJ[path[-1]]:
            if len(path) == n:
                if y == path[0]:
                    out.add(frozenset(frozenset(e) for e in zip(path, path[1:] + path[:1])))
            elif y not in path:
                go(path + [y])
    for x in ADJ:
        go([x])
    return out


THICK = ["P0", "L0", "P1", "L1", "P2", "L6"]
CYCLE = {frozenset(e) for e in zip(THICK, THICK[1:] + THICK[:1])}
assert not cycles(4) and frozenset(CYCLE) in cycles(6)


def place(k, r=1.0):
    t = math.radians(90 - 360 * k / 14)
    return (r * math.cos(t), r * math.sin(t))


AT = {f"P{i}": 2 * i for i in range(7)} | {f"L{i}": 2 * i + 1 for i in range(7)}
CHORDS = {(p, q) for p, q in EDGES if (AT[p] - AT[q]) % 14 not in (1, 13)}
assert CHORDS == {(f"P{(i + 3) % 7}", f"L{i}") for i in range(7)}

ALT = ("Fourteen dots on a circle, by turns black dots for the points 0 to 6 and white dots for the lines L_0 to L_6. "
       "Neighbours on the circle are joined, and seven chords join each line L_i to the point i + 3. A closed path of "
       "six thick edges goes through 0, L_0, 1, L_1, 2 and L_6.")


@figure("g25-plax-heawood", size=(FULL * 0.6, 2.7), alt=ALT)
def plot(a):
    for p, q in sorted(EDGES):
        thick = frozenset((p, q)) in CYCLE
        a.segment(place(AT[p]), place(AT[q]), color="accent" if thick else "muted", width=2.0 if thick else 0.8)
    for v, k in AT.items():
        name = v[1:] if v[0] == "P" else f"L_{v[1:]}"
        a.point(place(k), name, pos=90 - 360 * k / 14, hollow=v[0] == "L", r=2.3, size="footnotesize")
