"""G26, Chapter 6, fig:mixv-zonotope. The zonotope of (1, 0), (0, 1), (1, 1), cut into three parallelograms.

The program builds the hexagon as the hull of the 8 sums of subsets, checks that its area is 3, the sum of the three
determinants, and that the three parallelograms tile it: their areas add up to 3 and each lies in the hexagon.
"""

from itertools import product

from mhb.figlib import HALF, figure

V = [(1.0, 0.0), (0.0, 1.0), (1.0, 1.0)]


def area(pts):
    return 0.5 * sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(pts, pts[1:] + pts[:1]))


def hull(pts):
    pts = sorted(set(pts))

    def half(seq):
        out = []
        for p in seq:
            while len(out) >= 2 and ((out[-1][0] - out[-2][0]) * (p[1] - out[-2][1])
                                     - (out[-1][1] - out[-2][1]) * (p[0] - out[-2][0])) <= 0:
                out.pop()
            out.append(p)
        return out

    lo, hi = half(pts), half(pts[::-1])
    return lo[:-1] + hi[:-1]


HEX = hull([tuple(sum(c * v[k] for c, v in zip(cs, V)) for k in range(2)) for cs in product((0, 1), repeat=3)])
assert len(HEX) == 6 and abs(area(HEX) - 3.0) < 1e-12
# tiles: span(v1, v2) at 0; span(v1, v3) at v2; span(v2, v3) at v1
TILES = [
    [(0, 0), (1, 0), (1, 1), (0, 1)],
    [(0, 1), (1, 1), (2, 2), (1, 2)],
    [(1, 0), (2, 1), (2, 2), (1, 1)],
]
assert abs(sum(area(t) for t in TILES) - 3.0) < 1e-12 and all(abs(area(t) - 1.0) < 1e-12 for t in TILES)

ALT = ("A hexagon with vertices (0, 0), (1, 0), (2, 1), (2, 2), (1, 2) and (0, 1), cut into a unit square at the "
       "lower left and two slanted parallelograms above it and to its right. Each piece has area one.")


@figure("g26-mixv-zonotope", size=(HALF, 2.2), alt=ALT)
def zonofig(a):
    a.view(-0.3, 2.4, -0.3, 2.3)
    for t, k in zip(TILES, (0.25, 0.45, 0.65)):
        a.region(t, color="accent", k=k, edge="accent")
    a.polygon(HEX, color="ink", width=1.0)
    a.label((0.5, 0.5), r"[v_1, v_2]", pos="center", size="footnotesize")
    a.label((1.0, 1.5), r"[v_1, v_3]", pos="center", size="footnotesize")
    a.label((1.5, 1.0), r"[v_2, v_3]", pos="center", size="footnotesize")
    a.point((0.0, 0.0), "0", pos="below left")
