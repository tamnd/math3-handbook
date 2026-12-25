"""N20, Chapter 6, fig:fper-cut. A set of least perimeter with a double cone as data, and a minimum cut in a grid of pixels.

A is the unit disc and the data are {|y| < |x| tan(alpha)} with alpha = 35 degrees. The side of a pixel is 1/8. The program finds the
minimum cut for 8 neighbors with the costs 0.41421 h and 0.29289 h by augmenting paths, checks that the flow is the cost of the cut,
and compares the cost with 4 sin(alpha) = 2.294.
"""

import math
from collections import deque

from mhb.figlib import FULL, figure, tint

M, AL = 8, math.radians(35)
SIDE, DIAG = 41421, 29289
SPAN = range(-M - 1, M + 1)


def mid(p):
    return (p[0] + 0.5) / M, (p[1] + 0.5) / M


CELLS = [(i, j) for i in SPAN for j in SPAN]
FREE = {p for p in CELLS if math.hypot(*mid(p)) < 1}
DATA = {p for p in CELLS if abs(mid(p)[1]) < abs(mid(p)[0]) * math.tan(AL)}


def node(p):
    return p if p in FREE else ("black" if p in DATA else "white")


CAP = {}
for i, j in CELLS:
    for di, dj, w in ((1, 0, SIDE), (0, 1, SIDE), (1, 1, DIAG), (1, -1, DIAG)):
        p, q = (i, j), (i + di, j + dj)
        if q in set(CELLS) and (p in FREE or q in FREE):
            a, b = node(p), node(q)
            CAP.setdefault(a, {}).setdefault(b, 0)
            CAP.setdefault(b, {}).setdefault(a, 0)
            CAP[a][b] += w
            CAP[b][a] += w
START = {a: dict(row) for a, row in CAP.items()}


def reach():
    seen, todo = {"black": None}, deque(["black"])
    while todo and "white" not in seen:
        a = todo.popleft()
        for b, c in CAP[a].items():
            if c > 0 and b not in seen:
                seen[b] = a
                todo.append(b)
    return seen


flow = 0
while "white" in (seen := reach()):
    path = ["white"]
    while path[-1] != "black":
        path.append(seen[path[-1]])
    path.reverse()
    push = min(CAP[a][b] for a, b in zip(path, path[1:]))
    for a, b in zip(path, path[1:]):
        CAP[a][b] -= push
        CAP[b][a] += push
    flow += push
SET = {p for p in CELLS if (p in seen if p in FREE else p in DATA)}
cost = sum(c for a in seen for b, c in START[a].items() if b not in seen)
assert cost == flow
LENGTH = cost / 100000 / M
LIMIT = 4 * math.sin(AL)
assert abs(LIMIT - 2.294) < 5e-4 and abs(LENGTH - LIMIT) < 0.3, LENGTH
C, S = math.cos(AL), math.sin(AL)
ALT = ("In (a) a disc A with a double cone as data. Outside A the set is the double cone, and inside A it consists "
       "of the two caps to the left and right of two vertical chords. In (b) the same with square pixels: the light "
       "pixels are the data, and the darker pixels inside the disc are chosen by the minimum cut. The boundary is "
       "two straight vertical segments near the two chords.")


@figure("n20-fper-cut", size=(FULL * 0.95, 2.4), panels=2, share=True, alt=ALT)
def draw(a, b):
    r = (M + 1) / M
    y = r * math.tan(AL)
    for s in (1, -1):
        a.region([(s * C, -S), (s * r, -y), (s * r, y), (s * C, S)], color="accent", k=0.85)
        a.segment((s * C, S), (s * r, y), color="muted", width=0.8)
        a.segment((s * C, -S), (s * r, -y), color="muted", width=0.8)
        a.segment((0, 0), (s * C, S), color="muted", width=0.6, dash="dashed")
        a.segment((0, 0), (s * C, -S), color="muted", width=0.6, dash="dashed")
        a.segment((s * C, -S), (s * C, S), color="accent", width=1.6)
    a.circle((0, 0), 1, color="ink", width=0.7)
    a.label((0, 0.55), "A", pos="center")
    a.angle((0, 0), (1, 0), (C, S), label=r"\alpha", r=15)
    a.caption = r"$4 \sin 35^\circ = 2.294$"
    h = 1 / M
    for i, j in SET:
        inside = (i, j) in FREE
        b.path([(i * h, j * h), (i * h + h, j * h), (i * h + h, j * h + h), (i * h, j * h + h)], closed=True, color="white", width=0.3,
               fill=tint("accent", 0.7 if inside else 0.85), layer=1)
    for i, j in SET:
        for di, dj, p, q in ((1, 0, (1, 0), (1, 1)), (-1, 0, (0, 0), (0, 1)), (0, 1, (0, 1), (1, 1)), (0, -1, (0, 0), (1, 0))):
            t = (i + di, j + dj)
            if t not in SET and t in CELLS and (t in FREE or (i, j) in FREE):
                b.segment(((i + p[0]) * h, (j + p[1]) * h), ((i + q[0]) * h, (j + q[1]) * h), color="accent", width=1.6)
    b.circle((0, 0), 1, color="ink", width=0.7)
    b.caption = f"cost of the cut {LENGTH:.3f}"
