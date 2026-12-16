"""D12, Chapter 9, fig:flw-residual. A flow and its residual network.

The network has the arcs sa, sb, ab, at, bt with the capacities 2, 1, 2, 1, 2. The flow sends 2 along the path s, a,
b, t. The program builds the residual network: an arc uv with residual capacity c(u, v) - f(u, v) when this is
positive, and the reverse arc vu with residual capacity f(u, v) when the flow is positive. It checks that the
residual network has exactly the five arcs as, sb, ba, at, tb, and that the path s, b, a, t is the only path from s
to t in it, with the residual capacity 1.
"""

import math

from mhb.figlib import FULL, figure, style

POS = {"s": (0.0, 0.0), "a": (1.5, 0.9), "b": (1.5, -0.9), "t": (3.0, 0.0)}
CAP = {("s", "a"): 2, ("s", "b"): 1, ("a", "b"): 2, ("a", "t"): 1, ("b", "t"): 2}
FLOW = {("s", "a"): 2, ("s", "b"): 0, ("a", "b"): 2, ("a", "t"): 0, ("b", "t"): 2}


def residual(cap, flow):
    res = {}
    for (u, v), c in cap.items():
        if c - flow[(u, v)] > 0:
            res[(u, v)] = c - flow[(u, v)]
        if flow[(u, v)] > 0:
            res[(v, u)] = flow[(u, v)]
    return res


RES = residual(CAP, FLOW)
assert RES == {("a", "s"): 2, ("s", "b"): 1, ("b", "a"): 2, ("a", "t"): 1, ("t", "b"): 2}


def paths(u, seen):
    if u == "t":
        yield [u]
        return
    for (x, y) in RES:
        if x == u and y not in seen:
            for p in paths(y, seen | {y}):
                yield [u] + p


PATHS = list(paths("s", {"s"}))
assert PATHS == [["s", "b", "a", "t"]]
assert min(RES[(x, y)] for x, y in zip(PATHS[0], PATHS[0][1:])) == 1

R = 0.24
ALT = ("Two panels with the nodes s, a above b, and t. Left: the network with the labels flow/capacity sa 2/2, sb 0/1, "
       "ab 2/2, at 0/1, bt 2/2; the flow has value 2. Right: the residual network with the arcs a to s of residual "
       "capacity 2, s to b of 1, b to a of 2, a to t of 1 and t to b of 2. The arcs a to s, b to a and t to b point "
       "against the flow and are dashed.")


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


@figure("d12-flw-residual", size=(FULL, 2.0), panels=2, alt=ALT)
def residual_fig(a, b):
    for (x, y), k in CAP.items():
        draw_arc(a, POS[x], POS[y], f"{FLOW[(x, y)]}/{k}", "accent" if FLOW[(x, y)] else "ink",
                 style.CURVE if FLOW[(x, y)] else style.CTRL)
    nodes(a)
    a.label((1.5, -1.55), r"\text{the flow } f, \ |f| = 2", pos="center", size="footnotesize")
    for (x, y), r in RES.items():
        back = (y, x) in CAP
        draw_arc(b, POS[x], POS[y], str(r), "accent" if back else "ink", style.CTRL, "dashed" if back else "solid")
    nodes(b)
    b.label((1.5, -1.55), r"\text{the residual network } G_f", pos="center", size="footnotesize")
