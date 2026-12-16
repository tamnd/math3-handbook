"""D2, Chapter 6, fig:tfm-state-graph. The graph of states of the words with no two adjacent ones, and its matrix.

The method: the states are the last letters 0 and 1, and the program makes an edge s -> t for each letter t allowed
after s. It checks that the edges give the matrix with the rows (1, 1) and (1, 0), and that the word 01001 is a walk.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import WIDE, figure, tint  # noqa: E402
from tfmkit import edge, loop, node  # noqa: E402

EDGES = [(s, t) for s in (0, 1) for t in (0, 1) if not (s == 1 and t == 1)]
A = [[sum(1 for e in EDGES if e == (s, t)) for t in (0, 1)] for s in (0, 1)]
assert A == [[1, 1], [1, 0]]
WORD = "01001"
assert all((int(a), int(b)) in EDGES for a, b in zip(WORD, WORD[1:]))

ALT = ("Two circles, the states 0 and 1. State 0 has a loop labelled 0 and an arrow labelled 1 to state 1, drawn in "
       "colour. State 1 has an arrow labelled 0 back to state 0. Beside the graph is the matrix with the rows 1, 1 "
       "and 1, 0, and the word 01001 written as the walk 0, 1, 0, 0, 1.")

P = {0: (0.0, 0.0), 1: (2.4, 0.0)}
R = 0.32


@figure("d2-tfm-state-graph", size=(WIDE, 1.6), alt=ALT)
def state_graph(c):
    node(c, P[0], R, "0")
    node(c, P[1], R, "1", fill=tint("accent", 0.8))
    loop(c, P[0], R, 180, label="0")
    edge(c, P[0], P[1], R, k=0.25, color="accent", label="1", lpos="above")
    edge(c, P[1], P[0], R, k=0.25, label="0", lpos="below")
    c.label((5.0, 0.0), r"A = \begin{pmatrix} 1 & 1 \\ 1 & 0 \end{pmatrix}", pos="center", box=(1.3, 0.6))
    c.label((5.0, -0.95), r"01001:\ 0 \to 1 \to 0 \to 0 \to 1", pos="center", size="footnotesize",
            box=(2.0, 0.3))
