"""D12, Chapter 9, fig:flw-augment. An augmenting path and the flow after the augmentation.

The network and the flow are those of fig:flw-residual. The path s, b, a, t of the residual network has the residual
capacity 1, and it uses the arc ba, the reverse of ab. The program augments by 1: the flow on sb and at grows by 1 and
the flow on ab falls by 1. It checks that the new flow obeys the capacities and conservation, that its value is 3, and
that the cut ({s}, {a, b, t}) has capacity 3, so the new flow is maximum.
"""

import math

from mhb.figlib import FULL, figure, style

POS = {"s": (0.0, 0.0), "a": (1.5, 0.9), "b": (1.5, -0.9), "t": (3.0, 0.0)}
CAP = {("s", "a"): 2, ("s", "b"): 1, ("a", "b"): 2, ("a", "t"): 1, ("b", "t"): 2}
FLOW = {("s", "a"): 2, ("s", "b"): 0, ("a", "b"): 2, ("a", "t"): 0, ("b", "t"): 2}
RES = {}
for (u, v), k in CAP.items():
    if k - FLOW[(u, v)] > 0:
        RES[(u, v)] = k - FLOW[(u, v)]
    if FLOW[(u, v)] > 0:
        RES[(v, u)] = FLOW[(u, v)]
PATH = ["s", "b", "a", "t"]
ARCS = list(zip(PATH, PATH[1:]))
D = min(RES[e] for e in ARCS)
assert D == 1
NEW = dict(FLOW)
for u, v in ARCS:
    if (u, v) in CAP:
        NEW[(u, v)] += D
    else:
        NEW[(v, u)] -= D
assert NEW == {("s", "a"): 2, ("s", "b"): 1, ("a", "b"): 1, ("a", "t"): 1, ("b", "t"): 2}
assert all(0 <= NEW[e] <= CAP[e] for e in CAP)
for v in "ab":
    assert sum(f for (x, y), f in NEW.items() if y == v) == sum(f for (x, y), f in NEW.items() if x == v)
assert sum(f for (x, y), f in NEW.items() if x == "s") == 3 == CAP[("s", "a")] + CAP[("s", "b")]

R = 0.24
ALT = ("Two panels with the nodes s, a above b, and t. Left: the residual network of the previous figure, with the "
       "path s to b, b to a, a to t in the accent; each of its arcs has residual capacity at least 1. Right: the flow "
       "after the augmentation by 1, with the labels sa 2/2, sb 1/1, ab 1/2, at 1/1, bt 2/2 and the value 3. The flow "
       "on ab fell from 2 to 1.")


def short(p, q, r):
    dx, dy = q[0] - p[0], q[1] - p[1]
    n = math.hypot(dx, dy)
    return (p[0] + dx * r / n, p[1] + dy * r / n), (q[0] - dx * r / n, q[1] - dy * r / n)


def draw_arc(c, p, q, text, color="ink", width=style.CTRL, dash="solid"):
    a, b = short(p, q, R + 0.03)
    c.arrow(a, b, color=color, width=width, dash=dash)
    dx, dy = q[0] - p[0], q[1] - p[1]
    n = math.hypot(dx, dy)
    side = 1 if (dx > 0 or (dx == 0 and dy > 0)) else -1
    mid = ((p[0] + q[0]) / 2 - side * dy / n * 0.2, (p[1] + q[1]) / 2 + side * dx / n * 0.2)
    c.label(mid, text, pos="center", size="scriptsize", color=color, halo=True)


def nodes(c):
    for v, p in POS.items():
        c.circle(p, R, color="ink", width=style.CTRL, fill="white")
        c.label(p, v, pos="center", size="footnotesize")


@figure("d12-flw-augment", size=(FULL, 2.0), panels=2, alt=ALT)
def augment(a, b):
    for (x, y), r in RES.items():
        on = (x, y) in ARCS
        draw_arc(a, POS[x], POS[y], str(r), "accent" if on else "muted", style.CURVE if on else style.CTRL)
    nodes(a)
    a.label((1.5, -1.55), r"\text{the path } s, b, a, t \text{ in } N_f", pos="center", size="footnotesize")
    for (x, y), k in CAP.items():
        changed = NEW[(x, y)] != FLOW[(x, y)]
        draw_arc(b, POS[x], POS[y], f"{NEW[(x, y)]}/{k}", "accent" if changed else "ink",
                 style.CURVE if changed else style.CTRL)
    nodes(b)
    b.label((1.5, -1.55), r"\text{the new flow}, \ |f| = 3", pos="center", size="footnotesize")
