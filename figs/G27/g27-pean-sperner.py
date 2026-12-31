"""G27, Chapter 1, fig:pean-sperner. The walk of ex:pean-sperner-walk.

The triangle e_0 e_1 e_2 is cut into six triangles by the midpoints m_01, m_12, m_02 and the centre c, with the labels
0, 1, 2 at e_0, e_1, e_2 and 0, 2, 0, 1 at m_01, m_12, m_02, c. The program checks that the labelling is a Sperner
labelling, counts the door faces (edges labelled 0 and 1) of each triangle as 2, 2, 0, 0, 1, 2, runs the walk from the
one door on the edge e_0 e_1, and checks that it passes e_1 m_01 c, e_0 m_01 c, e_0 m_02 c and stops at e_2 m_02 c,
the only fully labelled triangle.
"""

import itertools
import math

import numpy as np

from mhb.figlib import FULL, figure

P = {"e0": (0.0, 0.0), "e1": (1.0, 0.0), "e2": (0.5, math.sqrt(3) / 2)}
P["m01"] = tuple((np.add(P["e0"], P["e1"])) / 2)
P["m12"] = tuple((np.add(P["e1"], P["e2"])) / 2)
P["m02"] = tuple((np.add(P["e0"], P["e2"])) / 2)
P["c"] = tuple((np.add(np.add(P["e0"], P["e1"]), P["e2"])) / 3)
LAB = {"e0": 0, "e1": 1, "e2": 2, "m01": 0, "m12": 2, "m02": 0, "c": 1}
CARRIER = {"e0": {0}, "e1": {1}, "e2": {2}, "m01": {0, 1}, "m12": {1, 2}, "m02": {0, 2}, "c": {0, 1, 2}}
assert all(LAB[v] in CARRIER[v] for v in LAB)

TRI = [("e0", "m01", "c"), ("e1", "m01", "c"), ("e1", "m12", "c"), ("e2", "m12", "c"), ("e2", "m02", "c"),
       ("e0", "m02", "c")]


def doors(t):
    return [frozenset(e) for e in itertools.combinations(t, 2) if {LAB[e[0]], LAB[e[1]]} == {0, 1}]


assert [len(doors(t)) for t in TRI] == [2, 2, 0, 0, 1, 2]
full = [t for t in TRI if {LAB[v] for v in t} == {0, 1, 2}]
assert full == [("e2", "m02", "c")]

start = frozenset(("m01", "e1"))
walk, door = [], start
while True:
    nxt = [t for t in TRI if door in doors(t) and t not in walk]
    if not nxt:
        break
    t = nxt[0]
    walk.append(t)
    rest = [d for d in doors(t) if d != door]
    if not rest:
        break
    door = rest[0]
assert walk == [("e1", "m01", "c"), ("e0", "m01", "c"), ("e0", "m02", "c"), ("e2", "m02", "c")]

ALT = ("A triangle cut into six triangles by the midpoints of its sides and its centre. Each vertex carries a label 0, "
       "1 or 2. The edges whose ends have the labels 0 and 1 are thick. Arrows start at the thick piece of the bottom "
       "edge, cross three triangles through thick edges, and end in the shaded triangle at the top left, which has all "
       "three labels.")

NAME = {"e0": "e_0", "e1": "e_1", "e2": "e_2", "m01": "m_{01}", "m12": "m_{12}", "m02": "m_{02}", "c": "c"}
POS = {"e0": "below left", "e1": "below right", "e2": "above", "m01": "below", "m12": "right", "m02": "left",
       "c": 60}


def cen(t):
    return np.mean([P[v] for v in t], axis=0)


@figure("g27-pean-sperner", size=(FULL * 0.6, 2.4), alt=ALT)
def plot(a):
    a.region([P[v] for v in full[0]], color="accent", k=0.75)
    edges = {frozenset(e) for t in TRI for e in itertools.combinations(t, 2)}
    for e in edges:
        p, q = (P[v] for v in sorted(e))
        if {LAB[v] for v in e} == {0, 1}:
            a.segment(p, q, color="ink", width=2.2)
        else:
            a.segment(p, q, color="muted", width=0.6)
    stops = [np.array([0.75, 0.0])] + [cen(t) for t in walk]
    for p, q in zip(stops, stops[1:]):
        a.arrow(p, q, color="accent", width=1.0)
    for v in P:
        a.point(P[v], f"{NAME[v]}\\colon {LAB[v]}", pos=POS[v], r=1.8, size="footnotesize",
                gap=12.0 if v == "c" else None)
    a.view(-0.2, 1.2, -0.12, 0.95)
