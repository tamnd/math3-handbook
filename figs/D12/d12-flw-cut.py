"""D12, Chapter 9, fig:flw-cut. A cut of the network of fig:flw-opening, its forward and backward arcs.

The network and the flow are those of fig:flw-opening. The cut has the side S = {s, a, c}. The program checks that
the arcs from S to T are sb, ad and ce, that the arcs from T to S are ba and dc, that the net flow across the cut,
7 + 3 + 7 - 1 - 3, is 13, the value of the flow, and that the capacity of the cut is 8 + 6 + 9 = 23. Forward arcs are
in the first series colour and backward arcs in the second.
"""

import math

from mhb.figlib import FULL, figure, style, tint

POS = {"s": (0.0, 0.0), "a": (1.5, 0.9), "b": (1.5, -0.9), "c": (3.0, 0.9), "d": (3.0, -0.9),
       "e": (4.5, 0.9), "f": (4.5, -0.9), "t": (6.0, 0.0)}
CAP = {("s", "a"): 9, ("s", "b"): 8, ("b", "a"): 3, ("a", "c"): 4, ("a", "d"): 6, ("b", "d"): 7, ("d", "c"): 3,
       ("c", "e"): 9, ("d", "f"): 6, ("e", "f"): 2, ("e", "t"): 8, ("f", "t"): 9}
FLOW = {("s", "a"): 6, ("s", "b"): 7, ("b", "a"): 1, ("a", "c"): 4, ("a", "d"): 3, ("b", "d"): 6, ("d", "c"): 3,
        ("c", "e"): 7, ("d", "f"): 6, ("e", "f"): 0, ("e", "t"): 7, ("f", "t"): 6}
S = set("sac")
FWD = [e for e in CAP if e[0] in S and e[1] not in S]
BWD = [e for e in CAP if e[0] not in S and e[1] in S]
assert sorted(FWD) == [("a", "d"), ("c", "e"), ("s", "b")] and sorted(BWD) == [("b", "a"), ("d", "c")]
NET = sum(FLOW[e] for e in FWD) - sum(FLOW[e] for e in BWD)
VALUE = sum(f for (x, y), f in FLOW.items() if x == "s")
assert NET == VALUE == 13
CAPACITY = sum(CAP[e] for e in FWD)
assert CAPACITY == 23

R = 0.24
SIDE = {("b", "a"): -1, ("d", "c"): -1, ("e", "f"): -1}
ALT = ("The network of the opening figure with its flow. The nodes s, a and c are shaded: they form the side S of "
       "the cut. The arcs sb with flow 7, ad with flow 3 and ce with flow 7 go from S to T and are in the first "
       "colour. The arcs ba with flow 1 and dc with flow 3 go from T into S and are in the second colour. The net flow "
       "is 17 - 4 = 13, and the capacity of the cut is 8 + 6 + 9 = 23.")


def short(p, q, r):
    dx, dy = q[0] - p[0], q[1] - p[1]
    n = math.hypot(dx, dy)
    return (p[0] + dx * r / n, p[1] + dy * r / n), (q[0] - dx * r / n, q[1] - dy * r / n)


def draw_arc(c, p, q, text, color, width, side=1):
    a, b = short(p, q, R + 0.03)
    c.arrow(a, b, color=color, width=width)
    dx, dy = q[0] - p[0], q[1] - p[1]
    n = math.hypot(dx, dy)
    mid = ((p[0] + q[0]) / 2 - side * dy / n * 0.2, (p[1] + q[1]) / 2 + side * dx / n * 0.2)
    c.label(mid, text, pos="center", size="scriptsize", color=color, halo=True)


@figure("d12-flw-cut", size=(FULL, 2.2), alt=ALT)
def cut(c):
    for (x, y), k in CAP.items():
        col = "series1" if (x, y) in FWD else "series2" if (x, y) in BWD else "muted"
        draw_arc(c, POS[x], POS[y], f"{FLOW[(x, y)]}/{k}", col,
                 style.CURVE if col != "muted" else style.CTRL, SIDE.get((x, y), 1))
    for v, p in POS.items():
        c.circle(p, R, color="ink", width=style.CTRL, fill=tint("series1", 0.8) if v in S else "white")
        c.label(p, v, pos="center", size="footnotesize")
    c.label((6.0, -1.25), r"S = \{s, a, c\}", pos="left", size="footnotesize")
