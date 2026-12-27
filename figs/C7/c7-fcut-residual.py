"""C7, Chapter 4, fig:fcut-residual. The first plan of the example and its residual network with the costs.

The program checks the supplies, the cost 24, the ten residual arcs, that the thick cycle has the cost -2, and that no
other cycle through these arcs is cheaper."""

from itertools import permutations

from mhb.figlib import FULL, figure

COST = {"PX": 2, "PY": 3, "PZ": 6, "QX": 4, "QY": 1, "QZ": 2}
CAP = dict.fromkeys(COST, float("inf")) | {"QZ": 3}
FLOW = {"PX": 3, "PY": 0, "PZ": 2, "QX": 0, "QY": 2, "QZ": 2}
assert [sum(x for e, x in FLOW.items() if v in e) for v in "PQXYZ"] == [5, 4, 3, 2, 4]
assert sum(COST[e] * x for e, x in FLOW.items()) == 24
RES = {e: COST[e] for e in COST if FLOW[e] < CAP[e]} | {e[::-1]: -COST[e] for e in COST if FLOW[e] > 0}
assert len(RES) == 10
CYCLE = {"PY", "YQ", "QZ", "ZP"}
assert sum(RES[e] for e in CYCLE) == -2
costs = [sum(RES[e] for e in ("P" + y, y + "Q", "Q" + z, z + "P")) for y, z in permutations("XYZ", 2)
         if {"P" + y, y + "Q", "Q" + z, z + "P"} <= set(RES)]
assert min(costs) == -2

ALT = ("Two digraphs with the factories P and Q at the left and the shops X, Y and Z at the right. Left: solid arcs with the "
       "flow PX 3, PZ 2, QY 2 and QZ 2, and the dashed arcs PY and QX with the flow 0. Right: six solid forward arcs with the "
       "costs PX 2, PY 3, PZ 6, QX 4, QY 1 and QZ 2, and four dashed reverse arcs with the costs XP minus 2, ZP minus 6, YQ "
       "minus 1 and ZQ minus 2. The arcs PY, YQ, QZ and ZP are thick.")
P = {"P": (0, 3.6), "Q": (0, 1.2), "X": (4.6, 4.8), "Y": (4.6, 2.4), "Z": (4.6, 0)}
R = 0.29


def ends(p, q, off=0.0):
    d = ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** 0.5
    ux, uy = (q[0] - p[0]) / d, (q[1] - p[1]) / d
    g = (R * R - off * off) ** 0.5 + 0.04
    return ((p[0] + g * ux - off * uy, p[1] + g * uy + off * ux), (q[0] - g * ux - off * uy, q[1] - g * uy + off * ux))


def number(c, p, q, t, text):
    m = (p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1]))
    c.circle(m, 0.2, color="white", fill="white", width=0.2)
    c.label(m, text, pos="center", size="scriptsize")


def vertices(c):
    for v, p in P.items():
        c.circle(p, R, color="ink", fill="white", width=0.7)
        c.label(p, r"\mathrm{" + v + "}", pos="center", size="footnotesize")


@figure("c7-fcut-residual", size=(FULL, 2.4), panels=2, alt=ALT)
def residual(a, b):
    lines = {e: ends(P[e[0]], P[e[1]]) for e in COST}
    for e, (p, q) in lines.items():
        a.arrow(p, q, width=0.9, dash="solid" if FLOW[e] else "dashed")
    for e, (p, q) in lines.items():
        number(a, p, q, 0.24, str(FLOW[e]))
    vertices(a)
    a.caption = "the flow"
    lines = {}
    for e in RES:
        lines[e] = ends(P[e[0]], P[e[1]], 0.12 if e[::-1] in RES else 0.0)
    for e, (p, q) in lines.items():
        thick = e in CYCLE
        b.arrow(p, q, color="accent" if thick else "ink", width=1.8 if thick else 0.8,
                dash="solid" if e in COST else "dashed")
    for e, (p, q) in lines.items():
        number(b, p, q, 0.22 if e in COST else 0.6 if e == "YQ" else 0.66, str(RES[e]))
    vertices(b)
    b.caption = "residual arcs with their costs"
