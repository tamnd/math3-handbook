"""A3, Chapter 2, fig:cos-cayley-s3. Two Cayley graphs of S_3.

The elements of S_3 are permutations of 1, 2, 3, multiplied from right to left. An edge joins x to xg for a generator
g. On the left the generators are c = (1 2 3), drawn as arrows, and t = (1 2), drawn as dashed lines (t has order 2, so
the edge from x to xt and the edge back are drawn as one line). The powers of c sit on the inner triangle and the
elements c^k t on the outer one. On the right the generators are (1 2) and (2 3), and the graph is a hexagon whose
edges alternate. The program builds the graphs by right multiplication and checks that each has six vertices.
"""

import math

from mhb.figlib import FULL, figure

N = 3
E = (0, 1, 2)


def mul(p, q):
    return tuple(p[q[i]] for i in range(N))        # first q, then p


def cyc(s):
    """The permutation of 0, 1, 2 with the cycle s, written with the points 1, 2, 3."""
    p = list(E)
    for i, x in enumerate(s):
        p[x - 1] = s[(i + 1) % len(s)] - 1
    return tuple(p)


def name(p):
    if p == E:
        return "e"
    seen, out = set(), ""
    for i in range(N):
        if i in seen or p[i] == i:
            continue
        cyc_, j = [], i
        while j not in seen:
            seen.add(j)
            cyc_.append(str(j + 1))
            j = p[j]
        out += "(" + r"\,".join(cyc_) + ")"
    return out


C, T, T2 = cyc((1, 2, 3)), cyc((1, 2)), cyc((2, 3))
POW = [E, C, mul(C, C)]
INNER = POW
OUTER = [mul(x, T) for x in POW]                 # c^k t
assert len(set(INNER + OUTER)) == 6


def ang(k):
    return math.radians(90 + 120 * k)


POS = {}
for k in range(3):
    POS[INNER[k]] = (0.95 * math.cos(ang(k)), 0.95 * math.sin(ang(k)))
    POS[OUTER[k]] = (2.0 * math.cos(ang(k)), 2.0 * math.sin(ang(k)))

HEX = [E]
for i in range(5):
    HEX.append(mul(HEX[-1], T if i % 2 == 0 else T2))
assert len(set(HEX)) == 6 and mul(HEX[-1], T2) == E
HPOS = {x: (1.5 * math.cos(math.radians(90 + 60 * i)), 1.5 * math.sin(math.radians(90 + 60 * i)))
        for i, x in enumerate(HEX)}

ALT = ("Two graphs with six vertices labelled by permutations. In the left graph an inner triangle e, (1 2 3), "
       "(1 3 2) has arrows going counterclockwise, an outer triangle of the transpositions has arrows going "
       "clockwise, and three dashed spokes join each inner vertex to the outer vertex beyond it. The right graph is a "
       "hexagon whose sides alternate between solid lines for (1 2) and dashed lines for (2 3).")


def shrink(p, q, d=0.2):
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy)
    return (p[0] + d * dx / L, p[1] + d * dy / L), (q[0] - d * dx / L, q[1] - d * dy / L)


@figure("a3-cos-cayley-s3", size=(FULL, 2.4), panels=2, alt=ALT)
def cayley(a, b):
    for x in POS:
        y = mul(x, C)
        a.path(list(shrink(POS[x], POS[y])), color="series1", width=0.8, arrow="->")
        z = mul(x, T)
        if POS[x] < POS[z]:
            a.path(list(shrink(POS[x], POS[z])), color="series2", width=0.8, dash="dashed")
    for x, p in POS.items():
        a.point(p, r=1.8)
        r, t = math.hypot(*p), math.atan2(p[1], p[0])
        # beside e, and below the other two inner vertices (between spoke and edge), clear of all edges
        t, d = (t + 1.45, 0.42) if x == E else ((t + 1.31, 0.33) if x == C else (t - 1.31, 0.33))
        q = (p[0] * (r + 0.34) / r, p[1] * (r + 0.34) / r) if r > 1 else \
            (p[0] + d * math.cos(t), p[1] + d * math.sin(t))
        a.label(q, name(x), pos="center", size="footnotesize")
    a.caption = r"generators $(1\,2\,3)$ and $(1\,2)$"
    for i, x in enumerate(HEX):
        y = HEX[(i + 1) % 6]
        b.path(list(shrink(HPOS[x], HPOS[y], 0.15)), color="series1" if i % 2 == 0 else "series2", width=0.8,
               dash="solid" if i % 2 == 0 else "dashed")
    for x, p in HPOS.items():
        b.point(p, r=1.8)
        b.label((p[0] * 1.25, p[1] * 1.22), name(x), pos="center", size="footnotesize")
    b.caption = r"generators $(1\,2)$ and $(2\,3)$"
