"""D5, Chapter 3, fig:hgol-lines. The seven nonzero vectors of F_2^3 and the seven triples with the sum zero.

The corners of a triangle are 100, 010 and 001, the middles of the sides are the sums of two corners, and the center is
111. The program finds all triples of different nonzero vectors with the sum zero and checks that there are 7, that
six of them are the three sides and the three medians, and that the last one, 110, 101, 011, is the inscribed circle.
"""

from itertools import combinations
from math import dist, sqrt

from mhb.figlib import figure

P = {"100": (-sqrt(3), -1), "010": (sqrt(3), -1), "001": (0, 2)}


def add(u, v):
    return "".join(str((int(a) + int(b)) % 2) for a, b in zip(u, v))


for u, v in combinations(["100", "010", "001"], 2):
    P[add(u, v)] = tuple((a + b) / 2 for a, b in zip(P[u], P[v]))
P["111"] = (0, 0)
TRIPLES = [t for t in combinations(sorted(P), 3) if add(add(t[0], t[1]), t[2]) == "000"]
assert len(P) == 7 and len(TRIPLES) == 7


def flat(t):
    (a, b), (c, d), (e, f) = (P[v] for v in t)
    return abs((c - a) * (f - b) - (d - b) * (e - a)) < 1e-9


LINES = [t for t in TRIPLES if flat(t)]
assert len(LINES) == 6 and set(TRIPLES) - set(LINES) == {("011", "101", "110")}
assert all(abs(dist(P[v], (0, 0)) - 1) < 1e-9 for v in ("011", "101", "110"))

ALT = ("A triangle with the vectors 100, 010 and 001 at its corners, the vectors 110, 101 and 011 at the middles of "
       "its sides and 111 at its center. The three sides, the three segments from a corner through the center, and "
       "the circle through the middles of the sides each hold three of the seven points.")


@figure("d5-hgol-lines", size=(3.4, 2.7), alt=ALT)
def lines(c):
    c.circle((0, 0), 1, color="accent", width=1.0)
    for t in LINES:
        a, b = max(combinations(t, 2), key=lambda uv: dist(P[uv[0]], P[uv[1]]))
        c.segment(P[a], P[b], color="ink", width=0.9)
    where = {"100": "left", "010": "right", "001": "above", "110": "below", "101": "above left", "011": "above right"}
    for v, p in P.items():
        c.point(p, color="ink", r=2.6)
        if v != "111":
            c.label(p, v, pos=where[v], size="footnotesize", gap=5)
    c.label((0.2, 0), "111", pos="right", size="footnotesize", gap=3)
