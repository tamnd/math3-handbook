"""G1, Chapter 2, fig:tmap-initial-final. The universal properties of the initial and the final topology.

(a) X has the initial topology for maps f_i : X -> Y_i; one index i is drawn. A map g : Z -> X is continuous when each composite f_i o g
is continuous. (b) Y has the final topology for maps g_i : X_i -> Y. A map h : Y -> Z is continuous when each
composite h o g_i is continuous. The program places the nodes and checks that no arrow is shorter than its labels need.
"""

import math

from mhb.figlib import FULL, figure

A_NODES = {"Z": (0.0, -0.9), "X": (0.0, 0.9), "Y": (3.0, 0.9)}
B_NODES = {"X": (0.0, 0.9), "Y": (3.0, 0.9), "Z": (3.0, -0.9)}
TEX = {"a": {"Z": "Z", "X": "X", "Y": "Y_i"}, "b": {"X": "X_i", "Y": "Y", "Z": "Z"}}
SHRINK = 0.32
for nodes in (A_NODES, B_NODES):
    for p in nodes.values():
        for q in nodes.values():
            assert p == q or math.dist(p, q) > 3 * SHRINK
ALT = ("Two triangles of arrows. (a) An arrow g up from Z to X, an arrow f_i from X to Y_i, and a dashed arrow from Z "
       "to Y_i, the composite f_i o g. (b) An arrow g_i from X_i to Y, an arrow h down from Y to Z, and a dashed arrow "
       "from X_i to Z, the composite h o g_i.")


def arr(c, p, q, label, pos, dash="solid", at=0.5):
    d = math.dist(p, q)
    u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    a = (p[0] + SHRINK * u[0], p[1] + SHRINK * u[1])
    b = (q[0] - SHRINK * u[0], q[1] - SHRINK * u[1])
    c.arrow(a, b, width=0.7, label=label, pos=pos, at=at, dash=dash, color="ink" if dash == "solid" else "accent")


def nodes(c, ns, tex):
    for k, p in ns.items():
        c.label(p, tex[k], pos="center", size="footnotesize")


@figure("g1-tmap-initial-final", size=(FULL, 1.7), panels=2, alt=ALT)
def initial_final(a, b):
    for c in (a, b):
        c.view(-0.6, 3.6, -1.2, 1.2)
    n = A_NODES
    nodes(a, n, TEX["a"])
    arr(a, n["Z"], n["X"], "g", "left")
    arr(a, n["X"], n["Y"], "f_i", "above")
    arr(a, n["Z"], n["Y"], r"f_i \circ g", "below right", dash="dashed")
    n = B_NODES
    nodes(b, n, TEX["b"])
    arr(b, n["X"], n["Y"], "g_i", "above")
    arr(b, n["Y"], n["Z"], "h", "right")
    arr(b, n["X"], n["Z"], r"h \circ g_i", "below left", dash="dashed")
