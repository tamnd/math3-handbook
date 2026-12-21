"""G5, Chapter 10, fig:cup-rp2. The square of alpha on RP^2 as two projective lines that meet in one point.

(a) The Delta complex of RP^2 of Section 6.3: the unit square with each boundary point p glued to (1, 1) - p, the
edge a on the bottom from (0, 0) to (1, 0) and on the top from (1, 1) to (0, 1), the edge b on the left from (0, 0)
to (0, 1) and on the right from (1, 1) to (1, 0), and the diagonal c. The cocycle a* + c* is the segment from
(0.7, 0) to (0.3, 1), whose ends are glued, so it is a closed curve that crosses a and c once and misses b.
(b) RP^2 as the unit disc with antipodal points of the rim glued, with the two lines y = 0.35 x and y = -1.6 x
through the centre; their ends are antipodal, so each is a closed curve, and they meet only at the centre. The
program checks the gluing of the ends, the crossings of the curve in (a), the faces of sigma and tau, and the one
meeting point in (b).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

ARROWS = {((0, 0), (1, 0)): "a", ((1, 1), (0, 1)): "a", ((0, 0), (0, 1)): "b", ((1, 1), (1, 0)): "b",
          ((0, 0), (1, 1)): "c"}
TRIS = {r"\sigma": ((0, 0), (1, 1), (1, 0)), r"\tau": ((0, 0), (1, 1), (0, 1))}


def glue(p):
    return (1 - p[0], 1 - p[1])


def edge(p, q):
    if (p, q) in ARROWS:
        return ARROWS[(p, q)], 1
    return ARROWS[(q, p)], -1


def boundary(t):
    out = {}
    for i in range(3):
        f = t[:i] + t[i + 1:]
        x, s = edge(*f)
        out[x] = out.get(x, 0) + (-1) ** i * s
    return {k: v for k, v in out.items() if v}


assert boundary(TRIS[r"\sigma"]) == {"b": 1, "a": -1, "c": 1}
assert boundary(TRIS[r"\tau"]) == {"a": 1, "b": -1, "c": 1}
assert all(edge(t[0], t[1])[0] == "c" for t in TRIS.values())                      # the front edges
assert [edge(t[1], t[2])[0] for t in TRIS.values()] == ["b", "a"]                  # the back edges
P0, P1 = (0.7, 0.0), (0.3, 1.0)
assert np.allclose(glue(P0), P1)
s = 0.7 / 1.4                                   # (0.7 - 0.4 s, s) meets y = x once
assert 0 < s < 1 and abs((0.7 - 0.4 * s) - s) < 1e-12
assert all(0 < 0.7 - 0.4 * t < 1 for t in np.linspace(0, 1, 11))  # never reaches the sides x = 0 or x = 1
SLOPES = (0.35, -1.6)
ENDS = [np.array([1.0, m]) / math.hypot(1.0, m) for m in SLOPES]
for e in ENDS:
    assert abs(np.linalg.norm(e) - 1) < 1e-12 and np.allclose(-e, -1 * e)
assert SLOPES[0] != SLOPES[1]                  # two lines through the centre meet only there

ALT = ("Two pictures. Left: a square cut by a diagonal c, with the edges a on the bottom and the top and b on the "
       "sides, the arrows of opposite sides pointing opposite ways; a coloured slanted segment runs from the bottom "
       "edge to the top edge and crosses the diagonal once. Right: a disc whose antipodal rim points are glued, with "
       "two coloured lines through the centre that meet in one dot; the ends of each line carry the same mark.")

POS = {(0, 0): "below left", (1, 0): "below right", (1, 1): "above right", (0, 1): "above left"}


@figure("g5-cup-rp2", size=(FULL * 0.78, 2.0), panels=2, share=False, alt=ALT)
def plot(a, b):
    a.region([(0, 0), (1, 0), (1, 1), (0, 1)], color="series1", k=0.92)
    for (p, q), x in ARROWS.items():
        p, q = np.array(p, float), np.array(q, float)
        a.segment(p, q, width=0.8)
        a.arrow(p + 0.2 * (q - p), p + 0.32 * (q - p), width=0.9)
        m = p + 0.26 * (q - p)
        if x == "c":
            a.label(m, x, pos="above left", size="footnotesize")
        else:
            out = m - np.array([0.5, 0.5])
            a.label(m, x, pos=float(np.degrees(np.arctan2(out[1], out[0]))), size="footnotesize")
    a.label((0.84, 0.3), r"\sigma", pos="center", size="footnotesize")
    a.label((0.16, 0.7), r"\tau", pos="center", size="footnotesize")
    a.segment(P0, P1, color="series1", width=1.3)
    a.point(P0, r=1.8, color="series1")
    a.point(P1, r=1.8, color="series1")
    for p, name in {(0, 0): "v", (1, 1): "v", (1, 0): "w", (0, 1): "w"}.items():
        a.point(p, name, pos=POS[p], r=1.8, size="footnotesize")
    a.view(-0.2, 1.2, -0.2, 1.2)

    b.region([(math.cos(t), math.sin(t)) for t in np.linspace(0, 2 * math.pi, 145)], color="series1", k=0.92)
    b.circle((0, 0), 1.0, color="ink", width=0.9)
    for e, col, dash in zip(ENDS, ("series1", "series2"), ("solid", "dashed")):
        b.segment(-e, e, color=col, width=1.3, dash=dash)
        b.point(e, r=2.0, color=col)
        b.point(-e, r=2.0, color=col)
    b.point((0, 0), r=2.4)
    b.view(-1.2, 1.2, -1.2, 1.2)
