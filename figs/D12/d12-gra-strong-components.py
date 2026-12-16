"""D12, Chapter 6, fig:gra-strong-components. The running example, its strong components and the component graph.

The graph has the vertices a to h and the arcs ab, ac, bc, bd, ca, de, ef, fd, gh, hg, he. The program runs
alg:gra-kosaraju (a search of G with the lists in alphabetical order, then searches of the reverse graph in decreasing
order of finish times), checks the components 0 = {g, h}, 1 = {a, b, c}, 2 = {d, e, f} in the order found, checks them
against mutual reachability, and builds the component graph, whose arcs must go to larger numbers.
"""

import math

from mhb.figlib import FULL, figure, style, tint

V = "abcdefgh"
ARCS = ["ab", "ac", "bc", "bd", "ca", "de", "ef", "fd", "gh", "hg", "he"]
OUT = {v: sorted(a[1] for a in ARCS if a[0] == v) for v in V}
IN = {v: sorted(a[0] for a in ARCS if a[1] == v) for v in V}


def kosaraju():
    seen, order = set(), []

    def visit(u):
        seen.add(u)
        for v in OUT[u]:
            if v not in seen:
                visit(v)
        order.append(u)

    for u in V:
        if u not in seen:
            visit(u)
    comp = {}

    def mark(u, k):
        comp[u] = k
        for v in IN[u]:
            if v not in comp:
                mark(v, k)

    k = 0
    for u in reversed(order):
        if u not in comp:
            mark(u, k)
            k += 1
    return comp, order[::-1]


def reach(u):
    out, stack = {u}, [u]
    while stack:
        for v in OUT[stack.pop()]:
            if v not in out:
                out.add(v)
                stack.append(v)
    return out


COMP, ORDER = kosaraju()
assert "".join(ORDER) == "ghabdefc"
GROUPS = [sorted(v for v in V if COMP[v] == k) for k in range(3)]
assert GROUPS == [["g", "h"], ["a", "b", "c"], ["d", "e", "f"]]
assert all((COMP[u] == COMP[v]) == (v in reach(u) and u in reach(v)) for u in V for v in V)
CARCS = sorted({(COMP[a[0]], COMP[a[1]]) for a in ARCS if COMP[a[0]] != COMP[a[1]]})
assert CARCS == [(0, 2), (1, 2)] and all(i < j for i, j in CARCS)

ALT = ("Left: the graph on a to h. The vertices a, b, c sit in a shaded box numbered 1, the vertices d, e, f in a "
       "shaded box numbered 2, and g, h in a shaded box numbered 0. Arrows inside each box form cycles; the arcs b to "
       "d and h to e lead from the boxes 1 and 0 into the box 2. Right: three boxes 0 with g and h, 1 with a, b, c, "
       "and 2 with d, e, f, with arrows from 0 to 2 and from 1 to 2.")

R = 0.2
POS = {"a": (0, 1.6), "b": (1.2, 1.6), "c": (0.6, 0.7), "d": (2.5, 1.1), "e": (3.5, 0.35), "f": (2.5, -0.3),
       "g": (4.6, 1.6), "h": (4.6, 0.35)}
BEND = {"ac": 0.18, "ca": 0.18, "gh": 0.2, "hg": 0.2}
BOX = {1: (-0.4, 0.3, 1.6, 2.0), 2: (2.1, -0.7, 3.9, 1.5), 0: (4.2, -0.05, 5.0, 2.0)}
CPOS = {1: (6.3, 1.5), 0: (8.9, 1.5), 2: (7.6, 0.0)}
CW, CH = 1.25, 0.28


def bent(p, q, h, r0=R, r1=R, n=40):
    """Points of the quadratic curve from p to q bulging h times the length to the left, cut off at the circles."""
    (x0, y0), (x1, y1) = p, q
    cx, cy = (x0 + x1) / 2 - 2 * h * (y1 - y0), (y0 + y1) / 2 + 2 * h * (x1 - x0)
    pts = []
    for i in range(n + 1):
        t = i / n
        x = (1 - t) ** 2 * x0 + 2 * t * (1 - t) * cx + t * t * x1
        y = (1 - t) ** 2 * y0 + 2 * t * (1 - t) * cy + t * t * y1
        if math.dist((x, y), p) > r0 + 0.04 and math.dist((x, y), q) > r1 + 0.04:
            pts.append((x, y))
    return pts


@figure("d12-gra-strong-components", size=(FULL * 0.95, 1.9), alt=ALT)
def strong(c):
    for k, (x0, y0, x1, y1) in BOX.items():
        c.rounded_rect(x0, y0, x1, y1, 0.25, color=None, fill=tint("accent", 0.85))
        c.label((x0 + 0.05, y1 - 0.05), str(k), pos="center", size="footnotesize", color="accent")
    for a in ARCS:
        c.path(bent(POS[a[0]], POS[a[1]], BEND.get(a, 0.0)), color="ink", width=style.CTRL, arrow="->",
               smooth=True)
    for v, p in POS.items():
        c.circle(p, R, color="ink", width=style.CTRL, fill="white")
        c.label(p, v, pos="center", size="footnotesize")
    for k, (x, y) in CPOS.items():
        c.rounded_rect(x - CW / 2, y - CH, x + CW / 2, y + CH, 0.15, color="ink", width=style.CTRL,
                       fill=tint("accent", 0.85))
        c.label((x, y), rf"{k}\colon \{{" + ", ".join(GROUPS[k]) + r"\}", pos="center", size="footnotesize")
    for i, j in CARCS:
        (x0, y0), (x1, y1) = CPOS[i], CPOS[j]
        sx = 1 if x1 > x0 else -1
        c.arrow((x0 + sx * 0.2, y0 - CH - 0.04), (x1 - sx * 0.2, y1 + CH + 0.04), color="ink", width=style.CTRL)
