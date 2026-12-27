"""T8, Chapter 11, fig:dmet-gcd-graph. The graph of the large overlaps for psi = 1/8 and the numbers from 2 to 60.

An edge joins q and r if the measure of the intersection of A_q and A_r is at least twice the product of the measures. The program computes
all overlaps with exact fractions. The places of the points in the picture are fixed by hand, so that few edges cross.
"""

from fractions import Fraction as Fr
from math import gcd

from mhb.figlib import figure

PSI = Fr(1, 8)
A = {q: [(Fr(a, q) - PSI / q, Fr(a, q) + PSI / q) for a in range(1, q) if gcd(a, q) == 1] for q in range(2, 61)}
LEB = {q: sum(b - a for a, b in v) for q, v in A.items()}


def overlap(q, r):
    """The measure of the intersection of A_q and A_r; two pointers run through the sorted lists."""
    s, i, j, v, w = Fr(0), 0, 0, A[q], A[r]
    while i < len(v) and j < len(w):
        s += max(Fr(0), min(v[i][1], w[j][1]) - max(v[i][0], w[j][0]))
        if v[i][1] < w[j][1]:
            i += 1
        else:
            j += 1
    return s


EDGES = [(q, r) for q in A for r in A if q < r and overlap(q, r) >= 2 * LEB[q] * LEB[r]]
PLACE = {2: (3.18, 0), 3: (7.61, 0.28), 4: (4.93, 3.48), 5: (8.07, 4.23), 6: (0, 4.83), 8: (2.79, 1.96), 9: (2.47, 0.91),
         10: (6.34, 0), 12: (7.09, 5.73), 14: (9.38, 0.3), 15: (5.54, 2.22), 16: (2.49, 5.07), 18: (3.68, 4.13), 20: (0, 1.14),
         24: (4.53, 0), 25: (0.52, 3.26), 27: (0, 6.0), 28: (1.33, 6.0), 30: (4.02, 2.23), 36: (5.65, 0.9), 40: (5.77, 5.12),
         42: (1.15, 1.33), 45: (3.75, 6.0), 48: (3.05, 3.05), 50: (7.56, 2.72), 54: (9.6, 5.05), 56: (8.69, 6.0), 60: (1.69, 4.02)}
PRIMES = {2, 3, 5}
assert len(EDGES) == 34 and sum(gcd(q, r) > 1 for q, r in EDGES) == 28
assert sorted(PLACE) == sorted({x for e in EDGES for x in e})
assert not any(q in PRIMES and r in PRIMES for q, r in EDGES) and not any(p in PLACE for p in (7, 11, 13, 17, 19, 23, 29))

ALT = ("A graph with 28 points, each with a number from 2 to 60, and 34 edges. The numbers 2, 4, 6, 12, 15 and 60 "
       "have four or five edges each. 28 edges are solid, and 6 edges, for example between 4 and 15, are dashed: "
       "their numbers have no common divisor.")


@figure("t8-dmet-gcd-graph", size=(4.0, 2.7), alt=ALT)
def plot(c):
    c.view(-0.5, 10.1, -0.5, 6.5)
    for q, r in EDGES:
        c.segment(PLACE[q], PLACE[r], color="muted", width=0.7, dash="solid" if gcd(q, r) > 1 else "dashed")
    for q, p in PLACE.items():
        c.circle(p, 0.36, color="accent", width=0.7, fill="white")
        c.label(p, f"{q}", pos="center", size="footnotesize")
