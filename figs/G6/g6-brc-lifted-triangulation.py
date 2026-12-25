"""G6, Chapter 2, fig:brc-lifted-triangulation. Lifting triangles round a branch point with e_p = 2.

Near p and b the map is z -> z^2. On the right, b is the centre of a regular hexagon of six triangles, the k-th with
angles from 60k to 60(k + 1) degrees. On the left, p is the centre of a regular 12-gon of twelve triangles, the k-th
with angles from 30k to 30(k + 1) degrees; squaring doubles the angles, so it maps the k-th triangle onto the
(k mod 6)-th. One triangle of the hexagon is shaded, with its two lifts, the triangles 0 and 6 of the 12-gon. The
program checks these maps and the count of cells: 12 = 2 * 6 triangles, and 12 + 1 = 2 * (6 + 1) - (2 - 1) vertices.
"""

import cmath
import math

from mhb.figlib import FULL, figure

SHIFT = 3.0
LEFT = [cmath.exp(2j * math.pi * k / 12) for k in range(12)]
RIGHT = [cmath.exp(2j * math.pi * k / 6) for k in range(6)]
for k in range(12):
    assert abs(LEFT[k] ** 2 - RIGHT[k % 6]) < 1e-12 and abs(LEFT[(k + 1) % 12] ** 2 - RIGHT[(k + 1) % 6]) < 1e-12
LIFTS = [k for k in range(12) if k % 6 == 0]
assert LIFTS == [0, 6] and len(LEFT) == 2 * len(RIGHT)
assert len(LEFT) + 1 == 2 * (len(RIGHT) + 1) - (2 - 1)

ALT = ("On the right a regular hexagon cut into six triangles round its centre b, with one triangle shaded. On the left "
       "a regular twelve sided polygon cut into twelve triangles round its centre p, with two opposite triangles "
       "shaded, the two lifts of the shaded triangle. An arrow labelled f goes from left to right.")


def fan(ax, pts, c, shade):
    for k, z in enumerate(pts):
        w = pts[(k + 1) % len(pts)]
        tri = [(c, 0), (c + z.real, z.imag), (c + w.real, w.imag)]
        if k in shade:
            ax.region(tri, color="accent", k=0.7)
        ax.polygon(tri, width=0.6)


@figure("g6-brc-lifted-triangulation", size=(FULL * 0.8, 1.45), alt=ALT)
def plot(ax):
    fan(ax, LEFT, 0, LIFTS)
    fan(ax, RIGHT, SHIFT, [0])
    ax.point((0, 0), r=1.8)
    ax.label((0.33 * math.cos(math.radians(105)), 0.33 * math.sin(math.radians(105))), "p", pos="center", size="footnotesize")
    ax.point((SHIFT, 0), r=1.8)
    ax.label((SHIFT, 0.27), "b", pos="center", size="footnotesize")
    ax.arrow((1.3, 0), (1.7, 0), width=0.7)
    ax.label((1.5, 0), "f", pos="above", size="footnotesize")
