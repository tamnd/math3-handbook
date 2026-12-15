"""D1, Chapter 9, fig:konigsberg. The seven bridges of Königsberg, as a map and as a graph.

(a) A sketch of the town after Euler: the river flows between the banks B and C, around the island A, and its two
branches hold the land D between them. Seven bridges join the four pieces of land. (b) The graph with one vertex for
each piece of land and one edge for each bridge, the two pairs of parallel bridges drawn as bowed edges. The method:
the program keeps one list of bridges, draws both panels from it, and checks the degrees 5, 3, 3, 3.
"""

import os
import sys
from collections import Counter

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))

from mhb.figlib import FULL, figure, style  # noqa: E402

BRIDGES = [("A", "B"), ("A", "B"), ("A", "C"), ("A", "C"), ("A", "D"), ("B", "D"), ("C", "D")]
DEG = Counter(v for e in BRIDGES for v in e)
assert DEG == {"A": 5, "B": 3, "C": 3, "D": 3}
assert sum(DEG.values()) == 2 * len(BRIDGES)

ALT = ("Two panels. Left, a map: a river runs from left to right between an upper bank B and a lower bank C. An island "
       "A lies in the river, and to its right a tongue of land D lies between two branches of the river. Two bridges "
       "join A to B, two join A to C, one joins A to D, one joins B to D and one joins C to D. Right, the graph: four "
       "dots A, B, C, D, with two curved edges from A to B, two from A to C, and single edges A to D, B to D and C to "
       "D.")


def ellipse(cx, cy, rx, ry, n=80):
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    return np.stack([cx + rx * np.cos(t), cy + ry * np.sin(t)], axis=1)


def bow(c, p, q, b):
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    nrm = np.array([-d[1], d[0]])
    mid = (p + q) / 2 + b * nrm
    ts = np.linspace(0, 1, 40)
    c.path([(1 - t) ** 2 * p + 2 * (1 - t) * t * mid + t * t * q for t in ts], color="ink", width=style.VECTOR)


@figure("d1-konigsberg", size=(FULL, 2.0), panels=2, share=False, ratios=(1.35, 1), alt=ALT)
def konigsberg(a, b):
    # (a) the map: water between the banks, the island A and the land D
    a.region([(-2.0, -0.7), (2.0, -0.7), (2.0, 0.7), (-2.0, 0.7)], color="accent", k=0.72)
    a.region([(-2.0, 0.7), (2.0, 0.7), (2.0, 1.15), (-2.0, 1.15)], color="muted", k=0.7)
    a.region([(-2.0, -0.7), (2.0, -0.7), (2.0, -1.15), (-2.0, -1.15)], color="muted", k=0.7)
    a.region(ellipse(-0.75, 0.0, 0.6, 0.3), color="muted", k=0.7)
    t = np.linspace(np.pi / 2, 3 * np.pi / 2, 30)
    tip = [(0.75 + 0.32 * np.cos(s), 0.32 * np.sin(s)) for s in t]
    a.region(tip + [(2.0, -0.32), (2.0, 0.32)], color="muted", k=0.7)
    w = style.CURVE * 2.4
    for x in (-1.0, -0.5):
        a.segment((x, 0.27), (x, 0.7), color="ink", width=w)
        a.segment((x, -0.27), (x, -0.7), color="ink", width=w)
    a.segment((-0.15, 0.0), (0.43, 0.0), color="ink", width=w)
    a.segment((1.4, 0.32), (1.4, 0.7), color="ink", width=w)
    a.segment((1.4, -0.32), (1.4, -0.7), color="ink", width=w)
    a.label((-0.75, 0.0), r"A", pos="center")
    a.label((0.0, 0.93), r"B", pos="center")
    a.label((0.0, -0.93), r"C", pos="center")
    a.label((1.2, 0.0), r"D", pos="center")
    a.caption = "the town"
    # (b) the graph
    at = {"A": (-0.9, 0.0), "B": (0.0, 1.0), "C": (0.0, -1.0), "D": (0.9, 0.0)}
    bow(b, at["A"], at["B"], 0.22)
    bow(b, at["A"], at["B"], -0.22)
    bow(b, at["A"], at["C"], 0.22)
    bow(b, at["A"], at["C"], -0.22)
    for u, v in (("A", "D"), ("B", "D"), ("C", "D")):
        b.segment(at[u], at[v], color="ink", width=style.VECTOR)
    for v, where in (("A", "left"), ("B", "above"), ("C", "below"), ("D", "right")):
        b.point(at[v], v, pos=where, r=2.2)
    b.caption = "the graph"
