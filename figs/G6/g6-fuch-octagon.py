"""G6, Chapter 10, fig:fuch-octagon. A triangle with a vertex at infinity, the octagon with the angles pi/4, and the glued surface.

(a) The angles are alpha = 50 and beta = 65 degrees. The triangle lies above the unit circle over [-cos alpha, cos beta].
(b) The word a b a^-1 b^-1 c d c^-1 d^-1 is read counterclockwise from the lowest side. The program builds the four side pairings and
checks that the eight corners are one cycle and that the product of the pairings along the cycle is the identity.
(c) The loops a and c go round the holes. The loops b and d go once round the tube beside a hole, with the part behind dashed. Round
the point their ends have the order b a b a d c d c, as the word requires: the program checks this order.
"""

import cmath
import math

from mhb.figlib import FULL, figure

from fuchkit import ONE, act, geo, inv, moving, mul, outline, regular, xy

AL, BE = math.radians(50), math.radians(65)
WORD = [("a", 1), ("b", 1), ("a", -1), ("b", -1), ("c", 1), ("d", 1), ("c", -1), ("d", -1)]
COLOR = {"a": "series1", "b": "series2", "c": "series3", "d": "series4"}
Q = regular(8, math.pi / 4)
P = [Q[(k + 6) % 8] for k in range(8)]
assert abs(P[0].imag - P[1].imag) < 1e-12 and P[0].imag < 0

GLUE = {}
for i in range(8):
    j = next(j for j in range(8) if j != i and WORD[j][0] == WORD[i][0])
    GLUE[i] = ((j + 1) % 8, moving(P[i], P[(i + 1) % 8], P[(j + 1) % 8], P[j]))
v, h, seen = 0, ONE, []
while v not in seen:
    seen.append(v)
    w, g = GLUE[v]
    h, v = mul(h, inv(g)), w
assert v == 0 and len(seen) == 8 and all(abs(act(h, z) - z) < 1e-8 for z in (0.1, 0.3j, -0.4 + 0.2j))


def cubic(*q):
    """Points on a chain of cubic Bezier curves."""
    out = [q[0]]
    for k in range(0, len(q) - 1, 3):
        a, b, c, d = q[k:k + 4]
        out += [(1 - t) ** 3 * a + 3 * t * (1 - t) ** 2 * b + 3 * t * t * (1 - t) * c + t ** 3 * d
                for t in (n / 30 for n in range(1, 31))]
    return out


AX, BX, CX = 0.95, 0.6, 0.74
Z = 0.64  # the scale of panel (c)
LOOP = cubic(0j, -0.17 + 0.15j, -0.45 + 0.36j, -0.76 + 0.36j, -1.08 + 0.36j, -1.3 + 0.2j, -1.3 + 0j,
             -1.3 - 0.2j, -1.08 - 0.36j, -0.76 - 0.36j, -0.45 - 0.36j, -0.17 - 0.15j, 0j)
TOP = complex(-0.1, BX * math.sqrt(1 - ((CX - 0.1) / AX) ** 2))
HOLE = complex(-CX + 0.29, -0.015)
FRONT = cubic(HOLE, -0.35 + 0.02j, -0.15 + 0.0j, 0j, 0.06 + 0.12j, -0.0 + 0.25j, TOP)
BACK = cubic(TOP, TOP + 0.02 - 0.12j, HOLE + 0.12 + 0.14j, HOLE)
MID = FRONT.index(0j) if 0j in FRONT else min(range(len(FRONT)), key=lambda k: abs(FRONT[k]))
ends = [("a", LOOP[2]), ("a", LOOP[-3]), ("b", FRONT[MID - 2]), ("b", FRONT[MID + 2])]
ends += [({"a": "c", "b": "d"}[s], -z) for s, z in ends]
order = "".join(s for s, z in sorted(ends, key=lambda e: cmath.phase(e[1]) % (2 * math.pi)))
assert order in "babadcdc" * 2

ALT = ("(a) A shaded region over the unit half circle between two vertical lines, with the angles alpha and beta at its two lower "
       "corners. (b) In the unit disc a regular octagon with circular sides marked a, b, a, b, c, d, c, d with arrows. (c) A surface "
       "with two holes and four loops a, b, c, d through one point between the holes.")


@figure("g6-fuch-octagon", size=(FULL, 2.3), panels=3, alt=ALT)
def plot(a, b, c):
    a.view(-1.1, 1.1, -0.2, 1.95)
    x0, x1 = -math.cos(AL), math.cos(BE)
    A, B = (x0, math.sin(AL)), (x1, math.sin(BE))
    arc = [(math.cos(t), math.sin(t)) for t in (math.pi - AL + (BE - math.pi + AL) * k / 60 for k in range(61))]
    a.region([(x0, 1.95)] + arc + [(x1, 1.95)], color="muted", k=0.85)
    a.path([(math.cos(math.pi * k / 90), math.sin(math.pi * k / 90)) for k in range(91)], color="muted", width=0.6, dash="dashed")
    a.path(arc, color="ink", width=1.2)
    for x, y in (A, B):
        a.segment((x, 0), (x, y), color="muted", width=0.6, dash="dotted")
        a.segment((x, y), (x, 1.95), color="ink", width=1.2)
    a.segment((-1.1, 0), (1.1, 0), color="ink", width=1.0)
    a.angle(A, (x0 + math.sin(AL), A[1] + math.cos(AL)), (x0, 2), r"\alpha", r=12)
    a.angle(B, (x1, 2), (x1 - math.sin(BE), B[1] + math.cos(BE)), r"\beta", r=12)
    a.label((x0, 0), r"-\cos \alpha", pos="below", size="footnotesize", gap=4)
    a.label((x1, 0), r"\cos \beta", pos="below", size="footnotesize", gap=4)

    b.region(xy(outline(P)), color="muted", k=0.85)
    b.circle((0, 0), 1, color="ink", width=0.8)
    for k, (s, e) in enumerate(WORD):
        g = geo(P[k], P[(k + 1) % 8]) if e == 1 else geo(P[(k + 1) % 8], P[k])
        b.path(xy(g), color=COLOR[s], width=1.4)
        n = len(g) // 2
        b.path(xy(g[n - 1:n + 2]), color=COLOR[s], width=1.4, arrow="->")
        b.label((g[n].real, g[n].imag), s, pos=90 + 45 * k, color=COLOR[s], gap=5)
    for p in P:
        b.point((p.real, p.imag), r=1.6)

    c.view(-1.1, 1.1, -1.0, 1.0)
    sc = lambda pts: [(Z * complex(p).real, Z * complex(p).imag) for p in pts]
    lab = lambda z, *r, **k: c.label((Z * z.real, Z * z.imag), *r, **k)
    e = lambda t: complex(CX + AX * math.cos(t), BX * math.sin(t))
    t0 = math.acos(-CX / AX)
    half = [e(-t0 + 2 * t0 * k / 90) for k in range(91)]
    o = half + [-z for z in half]
    c.region(sc(o), color="muted", k=0.85)
    c.path(sc(o), color="ink", width=0.9, closed=True)
    for s in (-1, 1):
        for q0, q1, rx, y0, ry in ((200, 340, 0.33, 0.055, 0.14), (28, 152, 0.27, -0.06, 0.1)):
            t = [math.radians(q0 + (q1 - q0) * k / 40) for k in range(41)]
            c.path(sc([complex(s * CX + rx * math.cos(u), y0 + ry * math.sin(u)) for u in t]), color="ink", width=0.8)
    for s, loop, tube in ((1, "a", "b"), (-1, "c", "d")):
        c.path(sc([s * z for z in LOOP]), color=COLOR[loop], width=1.2, closed=True)
        c.path(sc([s * z for z in FRONT]), color=COLOR[tube], width=1.2)
        c.path(sc([s * z for z in BACK]), color=COLOR[tube], width=1.0, dash="dashed")
    c.point((0, 0), r=2.0)
    lab(complex(-CX, 0.36), "a", pos="below", color=COLOR["a"], size="footnotesize", gap=2)
    lab(complex(CX, -0.36), "c", pos="above", color=COLOR["c"], size="footnotesize", gap=2)
    lab(TOP, "b", pos="above", color=COLOR["b"], gap=4)
    lab(-TOP, "d", pos="below", color=COLOR["d"], gap=4)
