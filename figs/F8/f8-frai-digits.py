"""F8, Chapter 9, fig:frai-digits. The digits graph on the vertices 0 to 7.

Two numbers i < j are joined when the binary digit of j at the place 2^i is 1. The program builds the edges from this
rule, checks that they are the twelve edges of the caption, and checks the neighbors of 3 among 4 to 7 (none) and the
edge from 3 to 11.
"""

import math

from mhb.figlib import FULL, figure

N = 8


def joined(a, b):
    i, j = min(a, b), max(a, b)
    return i != j and (j >> i) & 1 == 1


EDGES = [(i, j) for i in range(N) for j in range(i + 1, N) if joined(i, j)]
assert EDGES == [(0, 1), (0, 3), (0, 5), (0, 7), (1, 2), (1, 3), (1, 6), (1, 7), (2, 4), (2, 5), (2, 6), (2, 7)]
assert not any(joined(3, j) for j in range(4, 8)) and joined(3, 11)

ALT = ("Eight vertices on a circle, numbered 0 to 7, each with its binary digits, as 5 with 101. Twelve edges join "
       "the pairs 01, 03, 05, 07, 12, 13, 16, 17, 24, 25, 26 and 27.")


@figure("f8-frai-digits", size=(FULL * 0.72, 2.6), alt=ALT)
def digits(c):
    at = {}
    for v in range(N):
        a = math.pi / 2 - 2 * math.pi * v / N
        at[v] = (math.cos(a), math.sin(a))
    for i, j in EDGES:
        c.segment(at[i], at[j], color="ink", width=0.7)
    for v in range(N):
        c.point(at[v], r=2.2, color="accent")
        deg = 90 - 360 * v / N
        c.label(at[v], rf"{v}\ ({v:03b})", pos=deg, size="small", gap=4)
