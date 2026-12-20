"""F2, Chapter 4, fig:psc-partial-assignments. The tree of partial assignments of {p or q, not p, q -> r} in the order
p, q, r, as the depth-first search of Branch in examples/F2/sat walks it (0 before 1).

The program runs the same search: at each node it checks the formulas whose variables are all decided, cuts the node
when one is false, and stops at the first node of depth 3. It checks the six visited nodes, the three cuts named in
the caption, and that the node 1 is cut by not p.
"""

import math

from mhb.figlib import WIDE, figure

VARS = ["p", "q", "r"]
GAMMA = [
    (r"p \vee q", {"p", "q"}, lambda v: v["p"] | v["q"]),
    (r"\neg p", {"p"}, lambda v: 1 - v["p"]),
    (r"q \to r", {"q", "r"}, lambda v: (1 - v["q"]) | v["r"]),
]


def cut_by(s):
    v = dict(zip(VARS, map(int, s)))
    for tex, vs, f in GAMMA:
        if vs <= v.keys() and f(v) == 0:
            return tex
    return None


VISIT = []


def walk(s):
    VISIT.append(s)
    if cut_by(s):
        return None
    if len(s) == len(VARS):
        return s
    for b in "01":
        got = walk(s + b)
        if got:
            return got
    return None


FOUND = walk("")
assert FOUND == "011" and VISIT == ["", "0", "00", "01", "010", "011"]
CUTS = {s: cut_by(s) for s in ("1", "00", "010")}
assert CUTS == {"1": r"\neg p", "00": r"p \vee q", "010": r"q \to r"}

ALT = ("A tree with levels for p, q and r. The root has children 0 and 1. The node 1 is light and crossed, with the "
       "formula not p beside it, and nothing is drawn below it. Under 0 are 00, crossed with p or q, and 01. Under "
       "01 are 010, crossed with q implies r, and 011, which is in colour with the path from the root: it satisfies "
       "all three formulas.")


@figure("f2-psc-partial-assignments", size=(WIDE, 1.95), alt=ALT)
def partial(c):
    W, H = (WIDE - 0.12) * 2.54, (1.95 - 0.12) * 2.54
    c.view(0, W, 0, H)
    dy = 1.3
    P = {"": (5.2, H - 0.3), "0": (3.4, H - 0.3 - dy), "1": (7.0, H - 0.3 - dy), "00": (2.0, H - 0.3 - 2 * dy),
         "01": (4.8, H - 0.3 - 2 * dy), "010": (3.6, H - 0.3 - 3 * dy), "011": (6.3, H - 0.3 - 3 * dy)}
    for k, var in enumerate(VARS):
        c.label((0.15, H - 0.3 - (k + 0.5) * dy), var, pos="right", size="small", color="muted", gap=0)
    for s, (x, y) in P.items():
        if not s:
            continue
        px, py = P[s[:-1]]
        on = FOUND.startswith(s)
        visited = s in VISIT
        col = "accent" if on else ("ink" if visited else "light")
        ax, ay, bx, by = px + (x - px) * 0.1, py - 0.2, x - (x - px) * 0.1, y + 0.25
        c.segment((ax, ay), (bx, by), color=col, width=1.2 if on else 0.5)
        # the bit goes on the outer side of its edge, square to it
        dx, dy = bx - ax, by - ay
        n = math.hypot(dx, dy)
        nx, ny = ((dy, -dx) if s[-1] == "0" else (-dy, dx))
        c.label(((ax + bx) / 2 + 0.24 * nx / n, (ay + by) / 2 + 0.24 * ny / n), s[-1], pos="center",
                size="scriptsize", color="muted")
    for s, (x, y) in P.items():
        on = FOUND.startswith(s)
        visited = s in VISIT
        col = "accent" if on else ("ink" if visited else "muted")
        if s:
            c.label((x, y), s, pos="center", size="footnotesize", color=col)
        else:
            c.point((x, y), color="accent")
        if s in CUTS:
            d = 0.16
            cx, cy = x + 0.25 + 0.12 * len(s), y
            c.segment((cx - d, cy - d), (cx + d, cy + d), color=col, width=0.8)
            c.segment((cx - d, cy + d), (cx + d, cy - d), color=col, width=0.8)
            c.label((cx + 0.28, cy), CUTS[s], pos="right", size="footnotesize", color=col, gap=0)
