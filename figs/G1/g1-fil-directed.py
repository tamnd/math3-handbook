"""G1, Chapter 8, fig:fil-directed. Three directed sets.

(a) The natural numbers 0 < 1 < 2 < ..., a chain, drawn upward. (b) The Hasse diagram of the subsets of {1,2,3}
ordered by inclusion; the sets {1} and {2} are not comparable, and {1,2} is an upper bound of both (in the accent
colour). (c) Three partitions of [0,1]: P = {0, 1/2, 1}, Q = {0, 1/3, 1} and R = P u Q; P and Q are not comparable,
and R contains the points of both, so R comes after each. The program computes the covering edges of the subset
order from the definition, checks that {1} and {2} are not comparable with {1,2} above both, and checks that
P and Q are not comparable while R contains both.
"""

from fractions import Fraction as Fr
from itertools import combinations

from mhb.figlib import FULL, figure

SETS = [frozenset(s) for k in range(4) for s in combinations((1, 2, 3), k)]
EDGES = [(a, b) for a in SETS for b in SETS if a < b and len(b) == len(a) + 1]
assert len(EDGES) == 12
A, B, C = frozenset({1}), frozenset({2}), frozenset({1, 2})
assert not (A <= B or B <= A) and A <= C and B <= C
P = {Fr(0), Fr(1, 2), Fr(1)}
Q = {Fr(0), Fr(1, 3), Fr(1)}
R = P | Q
assert not (P <= Q or Q <= P) and P <= R and Q <= R
X = {1: -1.0, 2: 0.0, 3: 1.0}
ALT = ("Three panels. (a) Dots for 0, 1, 2, 3 and 4 stacked upward, joined by lines, with dots above to show that the "
       "chain goes on. (b) The eight subsets of the set 1, 2, 3 in four rows by size, from the empty set at the bottom "
       "to the whole set at the top, with lines for inclusion; the sets 1, 2 and the set 1 2 above them are coloured. "
       "(c) Three copies of the interval from 0 to 1 with tick marks: the first with a mark at one half, the second "
       "with a mark at one third, and the lowest with marks at both; arrows go from the upper two to the lowest.")


def pos(s):
    if not s:
        return (0.0, 0.0)
    if len(s) == 3:
        return (0.0, 3.0)
    if len(s) == 1:
        return (X[min(s)], 1.0)
    missing = ({1, 2, 3} - s).pop()
    return (-X[missing], 2.0)


def name(s):
    return r"\varnothing" if not s else r"\{" + ",".join(str(i) for i in sorted(s)) + r"\}"


@figure("g1-fil-directed", size=(FULL, 2.1), panels=3, share=False, ratios=(1, 1.6, 1.4), alt=ALT)
def directed(a, b, c):
    a.view(-1.2, 1.2, -0.4, 4.9)
    for n in range(5):
        if n:
            a.segment((0, n - 1), (0, n), color="ink", width=0.6)
        a.point((0, n), r=1.4)
        a.label((0, n), str(n), pos="right", size="scriptsize", gap=4)
    for y in (4.35, 4.55, 4.75):
        a.point((0, y), r=0.6, color="muted")
    b.view(-1.6, 1.6, -0.4, 3.4)
    hot = {A, B, C}
    for s, t in EDGES:
        accent = s in hot and t in hot
        b.segment(pos(s), pos(t), color="accent" if accent else "muted", width=1.0 if accent else 0.5)
    for s in SETS:
        col = "accent" if s in hot else "ink"
        b.point(pos(s), r=1.3, color=col)
        b.label(pos(s), name(s), pos="right" if pos(s)[0] >= 0 else "left", size="scriptsize", color=col, gap=3)
    c.view(-0.2, 1.15, -0.2, 1.1)
    rows = [(P, 0.85, "P"), (Q, 0.45, "Q"), (R, 0.0, "R")]
    for pts, y, t in rows:
        c.segment((0, y), (1, y), color="accent" if t == "R" else "ink", width=0.8)
        for p in pts:
            c.segment((float(p), y - 0.08), (float(p), y + 0.08), color="ink", width=0.8)
        c.label((-0.05, y), t, pos="left", size="scriptsize", gap=3)
    for p, l in ((Fr(1, 2), r"\tfrac12"), (Fr(1, 3), r"\tfrac13")):
        y = 0.85 if p in P else 0.45
        c.label((float(p), y), l, pos="above" if p in P else "below", size="footnotesize", gap=6)
    c.arrow((1.08, 0.85), (1.08, 0.06), color="muted")
    c.arrow((0.7, 0.4), (0.7, 0.06), color="muted")
