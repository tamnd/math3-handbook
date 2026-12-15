"""D1, Chapter 10, fig:euler-circuit. Hierholzer's algorithm on K_5 splices two closed trails into one circuit.

The vertices 0 to 4 sit on a regular pentagon. Left: the walk from 0 that goes on until it is stuck, the closed trail
0, 1, 2, 0, 3, 4, 0, with its steps. Middle: the edges left over form the closed trail 1, 3, 2, 4, 1 from the vertex
1 of the first trail. Right: the circuit 0, 1, 3, 2, 4, 1, 2, 0, 3, 4, 0 that puts the second trail into the first at
1. The method: the program checks that the two trails split the edges of K_5 and that the spliced list uses each
edge once.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from graphkit import complete, graph_plot, key, ring  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

POS = ring(5, 1.0)
EDGES = complete(5)
C1 = [0, 1, 2, 0, 3, 4, 0]
C2 = [1, 3, 2, 4, 1]
i = C1.index(1)
EULER = C1[:i] + C2 + C1[i + 1:]


def edges_of(w):
    return [key((w[j - 1], w[j])) for j in range(1, len(w))]


assert sorted(edges_of(C1) + edges_of(C2)) == sorted(EDGES)
assert sorted(edges_of(EULER)) == sorted(EDGES) and EULER[0] == EULER[-1]
LAB = [str(v) for v in range(5)]


def numbers(cv, w, color):
    for j, e in enumerate(edges_of(w), 1):
        p, q = POS[e[0]], POS[e[1]]
        m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        cv.label(m, str(j), pos="center", color=color, size="footnotesize", halo=True)


ALT = ("Three copies of the complete graph on five dots 0 to 4 at the corners of a pentagon. Left: six edges in "
       "colour, numbered 1 to 6 along the closed trail 0, 1, 2, 0, 3, 4, 0. Middle: the other four edges in thick "
       "black, numbered 1 to 4 along 1, 3, 2, 4, 1. Right: all ten edges numbered 1 to 10 along the circuit "
       "0, 1, 3, 2, 4, 1, 2, 0, 3, 4, 0.")


@figure("d1-euler-circuit", size=(FULL, 1.75), panels=3, alt=ALT)
def euler(a, b, c):
    graph_plot(a, POS, EDGES, labels=LAB, accent=edges_of(C1), light=edges_of(C2))
    numbers(a, C1, "accent")
    a.caption = "the first closed trail"
    graph_plot(b, POS, EDGES, labels=LAB, accent=edges_of(C2), light=edges_of(C1), accent_color="ink")
    numbers(b, C2, "ink")
    b.caption = "a closed trail from 1"
    graph_plot(c, POS, EDGES, labels=LAB, accent=EDGES)
    numbers(c, EULER, "accent")
    c.caption = "the spliced circuit"
