"""N3, Chapter 8, fig:cmap-sierpinski.

The Hutchinson operator H(A) = f_1(A) u f_2(A) u f_3(A) with f_i(x) = (x + v_i)/2 for the corners v_1 = (0, 0),
v_2 = (1, 0) and v_3 = (1/2, sqrt(3)/2) of a triangle, from the unit square B = [0, 1]^2. The set H^n(B) is the
union of the 3^n squares f_w(B) of side 2^(-n). The panels show B, H(B), H^2(B), H^3(B) and H^5(B), with the
triangle in dashed lines.

The method: the program builds the squares by applying the maps to their lower left corners and checks their
number and side. It also checks that the lower left corner of each square lies in the triangle, while the square B
sticks out of it.
"""

import math

from mhb.figlib import FULL, figure

V = ((0.0, 0.0), (1.0, 0.0), (0.5, math.sqrt(3) / 2))


def stage(n):
    corners, side = [(0.0, 0.0)], 1.0
    for _ in range(n):
        corners = [((x + v[0]) / 2, (y + v[1]) / 2) for v in V for (x, y) in corners]
        side /= 2
    return corners, side


def out_of_triangle(p):
    # The largest signed distance to the lines of the three sides; it is positive exactly outside the triangle.
    x, y = p
    s = math.sqrt(3)
    return max(-y, (y - s * x) / 2, (y - s * (1 - x)) / 2)


for n in range(6):
    cs, side = stage(n)
    assert len(cs) == 3 ** n and side == 2.0 ** -n
    # Each square f_w(B) contains the corner f_w(v_1) of the small triangle f_w(T).
    assert all(out_of_triangle(p) <= 1e-12 for p in cs)
assert out_of_triangle((0.0, 1.0)) > 0.3
STAGES = (0, 1, 2, 3, 5)
CAPS = ("$B$", "$H(B)$", "$H^2(B)$", "$H^3(B)$", "$H^5(B)$")
ALT = ("Five panels in a row. The first shows a unit square B with a dashed triangle drawn inside it on its lower "
       "edge. The second shows three squares of half the size at the corners of the "
       "triangle, the third nine squares, the fourth 27 squares, and the last 243 tiny squares that already "
       "look like the Sierpinski triangle, with holes of every size.")


@figure("n3-cmap-sierpinski", size=(FULL, 1.45), panels=5, share=False, aspect="equal", alt=ALT)
def sierpinski(*panels):
    for c, n, cap in zip(panels, STAGES, CAPS):
        c.view(-0.05, 1.05, -0.05, 1.05)
        corners, side = stage(n)
        for x, y in corners:
            c.region([(x, y), (x + side, y), (x + side, y + side), (x, y + side)], color="series1", k=0.35)
        c.polyline(list(V) + [V[0]], color="ink", width=0.4, dash="dashed")
        c.caption = cap
