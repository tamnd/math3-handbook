"""D12, Chapter 9, fig:flw-slow. A network where a poor choice of paths takes 2C augmentations.

The network has the arcs sa, sb, at, bt with the capacity C and the arc ab with the capacity 1. The program runs the
Ford-Fulkerson method with C = 50 and the paths s, a, b, t and s, b, a, t in turn (the second uses the reverse of ab).
It checks that each augmentation adds 1, that 2C = 100 augmentations reach the value 2C, and that shortest augmenting
paths (Edmonds-Karp) need 2 augmentations.
"""

import math
from collections import deque

from mhb.figlib import FULL, figure, style

POS = {"s": (0.0, 0.0), "a": (1.5, 0.9), "b": (1.5, -0.9), "t": (3.0, 0.0)}
C = 50
CAP = {("s", "a"): C, ("s", "b"): C, ("a", "b"): 1, ("a", "t"): C, ("b", "t"): C}


def res(f, u, v):
    return CAP.get((u, v), 0) - f.get((u, v), 0) + f.get((v, u), 0)


def push(f, path, d):
    for u, v in zip(path, path[1:]):
        back = min(d, f.get((v, u), 0))
        f[(v, u)] = f.get((v, u), 0) - back
        f[(u, v)] = f.get((u, v), 0) + d - back


def poor():
    f, k = {}, 0
    while True:
        p = ["s", "a", "b", "t"] if k % 2 == 0 else ["s", "b", "a", "t"]
        d = min(res(f, u, v) for u, v in zip(p, p[1:]))
        if d == 0:
            return f, k
        assert d == 1
        push(f, p, d)
        k += 1


def shortest():
    f, k = {}, 0
    while True:
        par, q = {"s": None}, deque(["s"])
        while q:
            u = q.popleft()
            for v in POS:
                if v not in par and res(f, u, v) > 0:
                    par[v] = u
                    q.append(v)
        if "t" not in par:
            return f, k
        p = ["t"]
        while par[p[-1]]:
            p.append(par[p[-1]])
        p.reverse()
        push(f, p, min(res(f, u, v) for u, v in zip(p, p[1:])))
        k += 1


FP, KP = poor()
FS, KS = shortest()
value = lambda f: f.get(("s", "a"), 0) + f.get(("s", "b"), 0)  # noqa: E731
assert KP == 2 * C and value(FP) == 2 * C
assert KS == 2 and value(FS) == 2 * C

R = 0.24
ALT = ("Two panels with the nodes s, a above b, and t. The arcs sa, sb, at and bt have capacity C, and the arc ab "
       "between a and b has capacity 1. Left: the path s, a, b, t in the first colour. Right: the path s, b, a, t, "
       "which runs back along ab, in the second colour. Each path adds 1 to the flow, so taking them in turn needs "
       "2C augmentations.")


def short(p, q, r):
    dx, dy = q[0] - p[0], q[1] - p[1]
    n = math.hypot(dx, dy)
    return (p[0] + dx * r / n, p[1] + dy * r / n), (q[0] - dx * r / n, q[1] - dy * r / n)


def draw(c, path, col, label):
    on = set(zip(path, path[1:]))
    for (x, y), k in CAP.items():
        hit = (x, y) in on or (y, x) in on
        a, b = short(POS[x], POS[y], R + 0.03)
        if (y, x) in on:
            a, b = b, a
        c.arrow(a, b, color=col if hit else "muted", width=style.CURVE if hit else style.CTRL)
        dx, dy = POS[y][0] - POS[x][0], POS[y][1] - POS[x][1]
        n = math.hypot(dx, dy)
        side = 1 if dx > 0 else -1
        mid = ((POS[x][0] + POS[y][0]) / 2 - side * dy / n * 0.2, (POS[x][1] + POS[y][1]) / 2 + side * dx / n * 0.2)
        c.label(mid, "C" if k == C else "1", pos="center", size="scriptsize", color=col if hit else "muted",
                halo=True)
    for v, p in POS.items():
        c.circle(p, R, color="ink", width=style.CTRL, fill="white")
        c.label(p, v, pos="center", size="footnotesize")
    c.label((1.5, -1.55), label, pos="center", size="footnotesize")


@figure("d12-flw-slow", size=(FULL, 2.0), panels=2, alt=ALT)
def slow(a, b):
    draw(a, ["s", "a", "b", "t"], "series1", r"\text{odd steps: } s, a, b, t")
    draw(b, ["s", "b", "a", "t"], "series2", r"\text{even steps: } s, b, a, t")
