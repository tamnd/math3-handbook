"""D12, Chapter 9, fig:flw-opening. A network of eight nodes with a maximum flow and a minimum cut.

The network has the source s, the sink t and the nodes a to f, with twelve arcs. The flow is given by hand. The
program checks that it obeys the capacities and conservation, that its value is 13, that the least capacity of a cut
over all 64 sets S with s in S and t not in S is 13, and that the set S = {s, a, b, d} is the only set with this
capacity. So the flow is maximum and the cut is minimum. Each arc carries the label flow/capacity; the arcs of the cut
and the nodes of S are in the accent.
"""

import itertools
import math

from mhb.figlib import FULL, figure, style, tint

POS = {"s": (0.0, 0.0), "a": (1.5, 0.9), "b": (1.5, -0.9), "c": (3.0, 0.9), "d": (3.0, -0.9),
       "e": (4.5, 0.9), "f": (4.5, -0.9), "t": (6.0, 0.0)}
CAP = {("s", "a"): 9, ("s", "b"): 8, ("b", "a"): 3, ("a", "c"): 4, ("a", "d"): 6, ("b", "d"): 7, ("d", "c"): 3,
       ("c", "e"): 9, ("d", "f"): 6, ("e", "f"): 2, ("e", "t"): 8, ("f", "t"): 9}
FLOW = {("s", "a"): 6, ("s", "b"): 7, ("b", "a"): 1, ("a", "c"): 4, ("a", "d"): 3, ("b", "d"): 6, ("d", "c"): 3,
        ("c", "e"): 7, ("d", "f"): 6, ("e", "f"): 0, ("e", "t"): 7, ("f", "t"): 6}
INNER = "abcdef"

assert all(0 <= FLOW[e] <= CAP[e] for e in CAP)
for v in INNER:
    assert sum(f for (x, y), f in FLOW.items() if y == v) == sum(f for (x, y), f in FLOW.items() if x == v)
VALUE = sum(f for (x, y), f in FLOW.items() if x == "s")
assert VALUE == 13


def cap(S):
    return sum(c for (x, y), c in CAP.items() if x in S and y not in S)


CUTS = {frozenset("s" + "".join(k)): cap(set("s" + "".join(k)))
        for r in range(7) for k in itertools.combinations(INNER, r)}
assert len(CUTS) == 64 and min(CUTS.values()) == VALUE
S = frozenset("sabd")
assert [k for k, v in CUTS.items() if v == VALUE] == [S]
CUT = [e for e in CAP if e[0] in S and e[1] not in S]
assert sorted(CUT) == [("a", "c"), ("d", "c"), ("d", "f")] and all(FLOW[e] == CAP[e] for e in CUT)

R = 0.24
SIDE = {("b", "a"): -1, ("d", "c"): -1, ("e", "f"): -1}

ALT = ("A network drawn from left to right: the source s, then a above b, c above d, e above f, and the sink t. "
       "Each arc is labelled flow/capacity: " + ", ".join(f"{x}{y} {FLOW[(x, y)]}/{CAP[(x, y)]}" for x, y in CAP) +
       f". The flow has value {VALUE}. The nodes s, a, b, d are shaded; the three arcs ac, dc and df that leave them "
       "are in the accent, all full, and their capacities 4, 3 and 6 sum to 13.")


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


@figure("d12-flw-opening", size=(FULL, 2.2), alt=ALT)
def opening(c):
    for (x, y), k in CAP.items():
        on = (x, y) in CUT
        draw_arc(c, POS[x], POS[y], f"{FLOW[(x, y)]}/{k}", "accent" if on else "ink",
                 style.CURVE if on else style.CTRL, SIDE.get((x, y), 1))
    for v, p in POS.items():
        c.circle(p, R, color="accent" if v in S else "ink", width=style.CTRL,
                 fill=tint("accent", 0.8) if v in S else "white")
        c.label(p, v, pos="center", size="footnotesize")
