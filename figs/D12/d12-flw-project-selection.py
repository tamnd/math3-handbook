"""D12, Chapter 9, fig:flw-project-selection. Project selection as a minimum cut.

Four projects P1 to P4 bring the profits 10, 7, 1, 3 and need tools: P1 needs T1 and T2, P2 needs T2, P3 needs T3 and
P4 needs T2 and T3. The tools T1, T2, T3 cost 4, 8, 5. The network has an arc from s to each project with its profit,
an arc from each tool to t with its cost, and an arc of infinite capacity from each project to each tool it needs.
The program finds the least cut over all 128 sets S with s in S and t not in S, and checks that it has capacity 16,
that its side S is {s, P1, P2, T1, T2}, and that the best plan by all 16 sets of projects is {P1, P2} with the net
profit 21 - 16 = 5.
"""

import itertools
import math

from mhb.figlib import FULL, figure, style, tint

PROFIT = {"P1": 10, "P2": 7, "P3": 1, "P4": 3}
COST = {"T1": 4, "T2": 8, "T3": 5}
NEEDS = {"P1": ["T1", "T2"], "P2": ["T2"], "P3": ["T3"], "P4": ["T2", "T3"]}
INF = 10 ** 6
CAP = {("s", p): w for p, w in PROFIT.items()}
CAP.update({(t, "t"): w for t, w in COST.items()})
CAP.update({(p, t): INF for p in NEEDS for t in NEEDS[p]})
INNER = list(PROFIT) + list(COST)


def cap(S):
    return sum(k for (x, y), k in CAP.items() if x in S and y not in S)


best = min((cap({"s", *k}), sorted(k)) for r in range(len(INNER) + 1) for k in itertools.combinations(INNER, r))
assert best == (16, ["P1", "P2", "T1", "T2"]), best
SIDE = {"s", "P1", "P2", "T1", "T2"}


def net(plan):
    tools = {t for p in plan for t in NEEDS[p]}
    return sum(PROFIT[p] for p in plan) - sum(COST[t] for t in tools)


plans = sorted(((net(k), sorted(k)) for r in range(5) for k in itertools.combinations(PROFIT, r)), reverse=True)
assert plans[0] == (5, ["P1", "P2"]) and plans[1][0] < 5
assert sum(PROFIT.values()) - best[0] == 5

POS = {"s": (0.0, 0.0), "t": (4.6, 0.0)}
POS.update({p: (1.5, 1.35 - 0.9 * i) for i, p in enumerate(PROFIT)})
POS.update({t: (3.1, 0.9 - 0.9 * i) for i, t in enumerate(COST)})
R = 0.24

ALT = ("The source s on the left, the projects P1 to P4 in a column, the tools T1 to T3 in a second column and the "
       "sink t on the right. Arcs from s to the projects carry the profits 10, 7, 1, 3; arcs from the tools to t "
       "carry the costs 4, 8, 5; grey arcs of infinite capacity join each project to the tools it needs. The nodes s, "
       "P1, P2, T1, T2 are shaded, and the four arcs of the minimum cut, s to P3 (1), s to P4 (3), T1 to t (4) and T2 "
       "to t (8), are in the accent. Their sum is 16, and the best plan, P1 with P2, earns 21 - 16 = 5.")


def short(p, q, r):
    dx, dy = q[0] - p[0], q[1] - p[1]
    n = math.hypot(dx, dy)
    return (p[0] + dx * r / n, p[1] + dy * r / n), (q[0] - dx * r / n, q[1] - dy * r / n)


@figure("d12-flw-project-selection", size=(FULL * 0.85, 2.4), alt=ALT)
def project(c):
    for (x, y), k in CAP.items():
        cut = x in SIDE and y not in SIDE
        a, b = short(POS[x], POS[y], R + 0.03)
        col = "accent" if cut else ("muted" if k == INF else "ink")
        c.arrow(a, b, color=col, width=style.CURVE if cut else style.CTRL)
        if k != INF:
            fr = 0.45
            m = (POS[x][0] + fr * (POS[y][0] - POS[x][0]), POS[x][1] + fr * (POS[y][1] - POS[x][1]))
            c.label(m, str(k), pos="center", size="scriptsize", color=col, halo=True)
    for v, p in POS.items():
        c.circle(p, R, color="ink", width=style.CTRL, fill=tint("accent", 0.8) if v in SIDE else "white")
        c.label(p, v if len(v) == 1 else f"{v[0]}_{v[1]}", pos="center", size="scriptsize")
