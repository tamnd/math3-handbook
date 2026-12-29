"""D9, Chapter 8, fig:shth-local. A sample of G(30, p) with p = 1.6/30, near the critical probability of a triangle,
drawn with the vertices on a circle. The sample has exactly one triangle, drawn with a shaded inside.

The program draws the graph from a fixed seed, checks that it has exactly one triangle, and checks the number of
edges quoted in the caption.
"""

import itertools
import math

import numpy as np

from mhb.figlib import figure, style

N = 30
P = 1.6 / N
SEED = 39
rng = np.random.default_rng(SEED)
EDGES = [(a, b) for a, b in itertools.combinations(range(N), 2) if rng.random() <= P]
ADJ = {v: set() for v in range(N)}
for a, b in EDGES:
    ADJ[a].add(b)
    ADJ[b].add(a)
TRI = [t for t in itertools.combinations(range(N), 3)
       if t[1] in ADJ[t[0]] and t[2] in ADJ[t[0]] and t[2] in ADJ[t[1]]]
assert len(TRI) == 1, TRI
assert len(EDGES) == 23, len(EDGES)
T = TRI[0]


def at(v):
    a = math.pi / 2 - 2 * math.pi * v / N
    return (math.cos(a), math.sin(a))


ALT = ("Thirty dots on a circle with 23 chords between them, a sample of a random graph. Three chords form the only "
       "triangle; they are drawn in a strong colour and the inside of the triangle is shaded. The other chords are "
       "grey.")


@figure("d9-shth-local", size=(2.6, 2.6), aspect="equal", alt=ALT)
def local(c):
    c.region([at(v) for v in T], color="accent", k=0.85)
    for a, b in EDGES:
        inside = a in T and b in T
        c.segment(at(a), at(b), color="accent" if inside else "muted",
                  width=style.CURVE if inside else style.CTRL)
    for v in range(N):
        c.point(at(v), r=1.6)
