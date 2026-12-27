"""C7, Chapter 4, fig:fcut-successive. Three rounds of successive shortest paths.

The program runs the algorithm with Bellman-Ford and checks the paths, the amounts 2, 1, 1, the potentials after each
round, and the total cost 16."""

from mhb.figlib import FULL, figure

CAP = {"sa": 2, "sb": 2, "ab": 2, "at": 2, "bt": 3}
COST = {"sa": 1, "sb": 3, "ab": 1, "at": 4, "bt": 1}
INF = float("inf")


def distances(flow):
    res = {e: (CAP[e] - flow[e], COST[e]) for e in CAP if flow[e] < CAP[e]}
    res |= {e[::-1]: (flow[e], -COST[e]) for e in CAP if flow[e] > 0}
    d, last = {"s": 0, "a": INF, "b": INF, "t": INF}, {}
    for _ in range(4):
        for e, (_, c) in res.items():
            if d[e[0]] + c < d[e[1]]:
                d[e[1]], last[e[1]] = d[e[0]] + c, e[0]
    path = "t"
    while path[0] != "s":
        path = last[path[0]] + path
    return d, path, min(res["".join(e)][0] for e in zip(path, path[1:]))


ROUNDS, flow, total = [], dict.fromkeys(CAP, 0), 0
for k in range(3):
    d, path, x = distances(flow)
    for e in map("".join, zip(path, path[1:])):
        if e in CAP:
            flow[e] += x
        else:
            flow[e[::-1]] -= x
    total += x * d["t"]
    ROUNDS.append((path, x, d, dict(flow)))
assert [(p, x) for p, x, _, _ in ROUNDS] == [("sabt", 2), ("sbt", 1), ("sbat", 1)] and total == 16
assert [tuple(d.values()) for _, _, d, _ in ROUNDS] == [(0, 1, 2, 3), (0, 2, 3, 4), (0, 2, 3, 6)]
assert ROUNDS[2][3] == {"sa": 2, "sb": 2, "ab": 1, "at": 1, "bt": 3}

ALT = ("Three copies of the network with s at the left, a above, b below and t at the right. Round 1: the thick path s, a, b, t. "
       "The arcs show flow and cost: sa 2 and 1, ab 2 and 1, bt 2 and 1. The arcs sb and at are dashed. The potentials of s, "
       "a, b, t are 0, 1, 2, 3. Round 2: the thick path s, b, t. The arcs show sa 2 and 1, sb 1 and 3, ab 2 and 1, bt 3 and 1, "
       "and at is dashed. The potentials are 0, 2, 3, 4. Round 3: the thick path s, b, a, t, with a thick arrow from b to a "
       "beside the arc ab. The arcs show sa 2 and 1, sb 2 and 3, ab 1 and 1, at 1 and 4, bt 3 and 1. The potentials are 0, 2, "
       "3, 6.")
P = {"s": (0, 0), "a": (2.1, 1.7), "b": (2.1, -1.7), "t": (4.2, 0)}
R = 0.3
SIDE = {"sa": "above left", "sb": "below left", "ab": "left", "at": "above right", "bt": "below right"}
OUT = {"s": "above", "a": "above", "b": "below", "t": "above"}


def ends(p, q, off=0.0):
    d = ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** 0.5
    ux, uy = (q[0] - p[0]) / d, (q[1] - p[1]) / d
    g = (R * R - off * off) ** 0.5 + 0.05
    return ((p[0] + g * ux - off * uy, p[1] + g * uy + off * ux), (q[0] - g * ux - off * uy, q[1] - g * uy + off * ux))


def draw(c, k):
    path, x, d, f = ROUNDS[k]
    used = {"".join(e) for e in zip(path, path[1:])}
    for e in CAP:
        both = e[::-1] in used
        p, q = ends(P[e[0]], P[e[1]], -0.13 if both else 0.0)
        thick = e in used
        c.arrow(p, q, color="accent" if thick else "ink", width=1.8 if thick else 0.8, dash="solid" if f[e] else "dashed")
        if f[e]:
            c.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), f"{f[e]}, {COST[e]}", pos=SIDE[e], size="scriptsize", gap=2.4)
        if both:
            p, q = ends(P[e[1]], P[e[0]], -0.13)
            c.arrow(p, q, color="accent", width=1.8)
    for v, p in P.items():
        c.circle(p, R, color="ink", fill="white", width=0.7)
        c.label(p, v, pos="center", size="footnotesize")
        y = p[1] + (R if OUT[v] == "above" else -R)
        c.label((p[0], y), str(d[v]), pos=OUT[v], size="footnotesize", gap=2.0, color="accent")
    c.caption = f"round {k + 1}: {x} unit" + ("s" if x > 1 else "")


@figure("c7-fcut-successive", size=(FULL, 1.8), panels=3, alt=ALT)
def successive(a, b, c):
    for k, panel in enumerate((a, b, c)):
        draw(panel, k)
