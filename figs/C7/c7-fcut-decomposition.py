"""C7, Chapter 4, fig:fcut-decomposition. A flow of value 4 and its decomposition into one cycle and three paths.

The program checks the conservation, the value 4, and that the cycle and the paths with their amounts add up to the
flow."""

from mhb.figlib import FULL, figure

FLOW = {"sa": 3, "sb": 1, "ac": 2, "ad": 1, "bc": 2, "cd": 1, "db": 1, "ct": 3, "dt": 1}
PARTS = [("bcdb", 1, "dotted"), ("sact", 2, "thick"), ("sadt", 1, "solid"), ("sbct", 1, "dashed")]
for v in "abcd":
    assert sum(x for e, x in FLOW.items() if e[1] == v) == sum(x for e, x in FLOW.items() if e[0] == v)
assert FLOW["sa"] + FLOW["sb"] == 4
total = dict.fromkeys(FLOW, 0)
for walk, x, _ in PARTS:
    for e in zip(walk, walk[1:]):
        total["".join(e)] += x
assert total == FLOW

ALT = ("Two digraphs with the vertices s at the left, a and c above, b and d below, and t at the right. Left: the flow with "
       "the numbers sa 3, sb 1, ac 2, ad 1, bc 2, cd 1, db 1, ct 3 and dt 1. Right: the same arcs, split into four parts. The "
       "dotted cycle goes from b to c to d and back to b. The thick solid path is s, a, c, t. The thin solid path is s, a, d, "
       "t. The dashed path is s, b, c, t. The arcs sa, bc and ct are drawn twice, because two parts use them.")
P = {"s": (0, 0), "a": (1.6, 1.35), "b": (1.6, -1.35), "c": (4.0, 1.35), "d": (4.0, -1.35), "t": (5.6, 0)}
R = 0.24
SIDE = {"sa": "above left", "sb": "below left", "ac": "above", "ad": "above right", "bc": "below right", "cd": "right",
        "db": "below", "ct": "above right", "dt": "below right"}
AT = {"ad": 0.22, "bc": 0.22}
LOOK = {"dotted": dict(color="ink", width=1.3, dash="dotted"), "thick": dict(color="accent", width=2.2),
        "solid": dict(color="ink", width=0.8), "dashed": dict(color="ink", width=1.0, dash="dashed")}


def ends(p, q, off=0.0):
    d = ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** 0.5
    ux, uy = (q[0] - p[0]) / d, (q[1] - p[1]) / d
    g = (R * R - off * off) ** 0.5 + 0.04
    return ((p[0] + g * ux - off * uy, p[1] + g * uy + off * ux), (q[0] - g * ux - off * uy, q[1] - g * uy + off * ux))


def vertices(c):
    for v, p in P.items():
        c.circle(p, R, color="ink", fill="white", width=0.7)
        c.label(p, v, pos="center", size="footnotesize")


@figure("c7-fcut-decomposition", size=(FULL, 1.75), panels=2, alt=ALT)
def decomposition(a, b):
    for e, x in FLOW.items():
        p, q = ends(P[e[0]], P[e[1]])
        a.arrow(p, q, width=0.8)
        t = AT.get(e, 0.5)
        a.label((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])), str(x), pos=SIDE[e], size="footnotesize", gap=2.4)
    vertices(a)
    a.caption = "the flow"
    for e in FLOW:
        users = [look for walk, _, look in PARTS if e in {"".join(z) for z in zip(walk, walk[1:])}]
        for i, look in enumerate(users):
            off = 0.0 if len(users) == 1 else (0.11 if i else -0.11)
            p, q = ends(P[e[0]], P[e[1]], off)
            b.arrow(p, q, **LOOK[look])
    vertices(b)
    b.caption = "one cycle and three paths"
