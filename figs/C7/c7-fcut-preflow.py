"""C7, Chapter 4, fig:fcut-preflow. The run of the example before and after step 4, as heights with the residual arcs.

The program runs the first three steps, computes the excesses and the residual arcs with their room, checks that no
residual arc goes down by more than one step, and that step 4 lifts a from 1 to 5."""

from mhb.figlib import FULL, figure

U = {"sa": 4, "sb": 2, "ab": 2, "at": 1, "bt": 3}
FLOW = {"sa": 4, "sb": 2, "ab": 2, "at": 1, "bt": 0}
EX = {v: sum(x for e, x in FLOW.items() if e[1] == v) - sum(x for e, x in FLOW.items() if e[0] == v) for v in "sabt"}
assert EX == {"s": -6, "a": 1, "b": 4, "t": 1}
ROOM = {e: U[e] - FLOW[e] for e in U if FLOW[e] < U[e]} | {e[::-1]: x for e, x in FLOW.items() if x > 0}
assert ROOM == {"bt": 3, "as": 4, "bs": 2, "ba": 2, "ta": 1}
BEFORE = {"s": 4, "a": 1, "b": 0, "t": 0}
AFTER = BEFORE | {"a": 1 + min(BEFORE[e[1]] for e in ROOM if e[0] == "a")}
assert AFTER["a"] == 5
for h in (BEFORE, AFTER):
    assert all(h[e[0]] <= h[e[1]] + 1 for e in ROOM)
assert [e for e in ROOM if BEFORE[e[0]] == BEFORE[e[1]] + 1] == []
assert [e for e in ROOM if AFTER[e[0]] == AFTER[e[1]] + 1] == ["as"]

ALT = ("Two pictures of the same residual arcs, with the height as the vertical direction from 0 to 5. The vertex s is at the "
       "height 4 with the excess minus 6, b and t are at the height 0 with the excesses 4 and 1, and a has the excess 1. The "
       "residual arcs with their room are a to s 4, b to s 2, b to a 2, t to a 1 and b to t 3. Left, before step 4: a is at the "
       "height 1, and the arc from a to s goes up. Right, after step 4: a is at the height 5, and the thick arc from a to s "
       "goes down by one step.")
X = {"s": 0.6, "a": 2.7, "b": 1.7, "t": 4.6}
R = 0.3
NAME = {"s": "above", "a": "right", "b": "below", "t": "below"}


def ends(p, q):
    d = ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** 0.5
    ux, uy = (q[0] - p[0]) / d * (R + 0.04), (q[1] - p[1]) / d * (R + 0.04)
    return (p[0] + ux, p[1] + uy), (q[0] - ux, q[1] - uy)


def draw(c, h, side):
    for y in range(6):
        c.segment((-0.3, y), (5.3, y), color="light", width=0.5)
        c.label((-0.3, y), str(y), pos="left", size="scriptsize", color="muted")
    for e, x in ROOM.items():
        p, q = ends((X[e[0]], h[e[0]]), (X[e[1]], h[e[1]]))
        down = h[e[0]] == h[e[1]] + 1
        c.arrow(p, q, color="accent" if down else "ink", width=1.8 if down else 0.8)
        c.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), str(x), pos=side[e], size="footnotesize", gap=2.4)
    for v in "sabt":
        p = (X[v], h[v])
        c.circle(p, R, color="ink", fill="white", width=0.8)
        c.label(p, str(EX[v]), pos="center", size="footnotesize")
        away = {"above": (p[0], p[1] + R), "below": (p[0], p[1] - R), "right": (p[0] + R, p[1])}[NAME[v]]
        c.label(away, v, pos=NAME[v], size="footnotesize", gap=2.0)


@figure("c7-fcut-preflow", size=(FULL, 2.55), panels=2, alt=ALT)
def preflow(a, b):
    draw(a, BEFORE, {"bt": "above", "as": "above right", "bs": "left", "ba": "above left", "ta": "above right"})
    a.caption = "before step 4"
    draw(b, AFTER, {"bt": "above", "as": "above", "bs": "left", "ba": "right", "ta": "right"})
    b.caption = "after step 4"
